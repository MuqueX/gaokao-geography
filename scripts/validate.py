#!/usr/bin/env python3
"""校验 data/ 目录下的高考试卷 YAML 是否符合项目数据规范。

核心约束：
1. 每道题必须有 id / type / stem / answer，且不得含占位符；
2. 综合题的每个小问必须显式标注 rubric_status；
3. rubric_status=found 时，rubric 与 rubric_source 必须同时非空；
4. rubric_status 为 not_found / pending / not_applicable 时，rubric 必须为 null，
   以杜绝“未找到却填写内容”的编造行为；
5. verified=true 的题目必须有可核对的来源链接。

用法：python3 scripts/validate.py [路径 ...]
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path
from typing import Any

import yaml

RUBRIC_STATUSES = {"found", "not_found", "pending", "not_applicable"}
COMPREHENSIVE_KEYWORDS = ("综合", "非选择", "材料", "论述", "简答", "分析")
PLACEHOLDERS = ("TODO", "此处填写", "待填写", "PLACEHOLDER", "示例占位")
REQUIRED_META = ("year", "paper", "region", "subject", "exam_type", "source", "completeness")


class FileChecker:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.questions = 0

    def err(self, loc: str, msg: str) -> None:
        self.errors.append(f"{self.path} [{loc}] {msg}")

    def warn(self, loc: str, msg: str) -> None:
        self.warnings.append(f"{self.path} [{loc}] {msg}")

    # ---------- meta ----------
    def check_meta(self, meta: Any) -> None:
        if not isinstance(meta, dict):
            self.err("meta", "缺少 meta 或格式不是字典")
            return
        for key in REQUIRED_META:
            if key not in meta:
                self.err("meta", f"缺少必填字段 {key}")
        year = meta.get("year")
        if not isinstance(year, int):
            self.err("meta.year", "必须是整数年份")
        elif not 1977 <= year <= date.today().year + 1:
            self.err("meta.year", f"年份 {year} 超出合理范围（1977 至今）")
        if meta.get("completeness") not in {"full", "partial"}:
            self.err("meta.completeness", "必须为 full 或 partial")
        source = meta.get("source")
        if not isinstance(source, dict):
            self.err("meta.source", "必须是包含 name/url/accessed 的字典")
            return
        for key in ("name", "url", "accessed"):
            if key not in source:
                self.err("meta.source", f"缺少字段 {key}")
        if not str(source.get("name") or "").strip():
            self.err("meta.source.name", "来源名称不能为空")

    # ---------- 题目 ----------
    def check_questions(self, questions: Any, loc: str, ids: set[str]) -> None:
        if not isinstance(questions, list) or not questions:
            self.err(loc, "questions 必须是非空列表")
            return
        for idx, q in enumerate(questions):
            self.check_question(q, f"{loc}[{idx}]", ids)

    def check_question(self, q: Any, loc: str, ids: set[str]) -> None:
        if not isinstance(q, dict):
            self.err(loc, "题目必须是字典")
            return

        qid = str(q.get("id") or "").strip()
        if not qid:
            self.err(loc, "缺少 id")
        elif qid in ids:
            self.err(loc, f"id 重复：{qid}")
        else:
            ids.add(qid)
        loc = f"题目 {qid or loc}"

        qtype = str(q.get("type") or "").strip()
        if not qtype:
            self.err(loc, "缺少 type")

        stem = str(q.get("stem") or "").strip()
        if not stem:
            self.err(loc, "题干 stem 不能为空")
        elif any(token in stem for token in PLACEHOLDERS):
            self.err(loc, "题干含占位符，说明尚未录入真实内容")
        if "verified" in q and not isinstance(q["verified"], bool):
            self.err(loc, "verified 必须是布尔值")

        sub_questions = q.get("sub_questions")
        if sub_questions:
            if not isinstance(sub_questions, list):
                self.err(loc, "sub_questions 必须是列表")
                return
            for sub in sub_questions:
                self.check_question(sub, f"{loc}.sub", ids)
            return

        self.questions += 1
        self.check_leaf(q, loc)

    def check_leaf(self, q: dict, loc: str) -> None:
        qtype = str(q.get("type") or "")
        answer = str(q.get("answer") or "").strip()
        if not answer:
            self.err(loc, "缺少参考答案 answer")
        elif any(token in answer for token in PLACEHOLDERS):
            self.err(loc, "答案含占位符")

        is_comprehensive = any(k in qtype for k in COMPREHENSIVE_KEYWORDS)
        status = q.get("rubric_status")
        if status not in RUBRIC_STATUSES:
            self.err(loc, f"rubric_status 必须为 {sorted(RUBRIC_STATUSES)} 之一")
            return
        rubric = q.get("rubric")
        rubric_source = q.get("rubric_source")

        if status == "found":
            if not isinstance(rubric, str) or not rubric.strip():
                self.err(loc, "rubric_status=found 时 rubric 必须为评分细则原文")
            elif any(token in rubric for token in PLACEHOLDERS):
                self.err(loc, "评分细则含占位符")
            if not isinstance(rubric_source, str) or not rubric_source.strip():
                self.err(loc, "rubric_status=found 时必须填写 rubric_source")
        else:
            if rubric is not None:
                self.err(loc, f"rubric_status={status} 时 rubric 必须为 null（找不到就不要写）")
            if rubric_source is not None and status != "not_applicable":
                self.warn(loc, "未找到评分细则却填写了 rubric_source，请确认")
            if status == "not_applicable" and is_comprehensive:
                self.err(loc, "综合类题目不允许标注 not_applicable，请改为 found / not_found / pending")

        if q.get("verified") is True and status == "found":
            if not str(rubric_source or "").strip():
                self.err(loc, "已核验题目缺少评分细则来源")


def check_file(path: Path) -> FileChecker:
    checker = FileChecker(path)
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        checker.err("yaml", f"解析失败：{exc}")
        return checker
    except OSError as exc:
        checker.err("file", f"读取失败：{exc}")
        return checker

    if not isinstance(data, dict):
        checker.err("root", "文件根节点必须是字典")
        return checker

    unknown = set(data) - {"meta", "sections"}
    for key in sorted(unknown):
        checker.warn("root", f"未知字段 {key}")

    checker.check_meta(data.get("meta"))
    meta = data.get("meta") or {}
    if isinstance(meta, dict):
        year = meta.get("year")
        if isinstance(year, int) and path.parent.name.isdigit() and int(path.parent.name) != year:
            checker.warn("meta.year", f"与所在目录 {path.parent.name} 不一致")

    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        checker.err("sections", "必须是非空列表")
        return checker

    ids: set[str] = set()
    total_score = 0.0
    has_scores = False
    for idx, section in enumerate(sections):
        if not isinstance(section, dict):
            checker.err(f"sections[{idx}]", "section 必须是字典")
            continue
        if not str(section.get("name") or "").strip():
            checker.err(f"sections[{idx}]", "缺少 name")
        checker.check_questions(section.get("questions"), f"sections[{idx}]", ids)
        for q in section.get("questions") or []:
            if isinstance(q, dict) and isinstance(q.get("score"), (int, float)):
                total_score += q["score"]
                has_scores = True

    declared = meta.get("total_score") if isinstance(meta, dict) else None
    if isinstance(declared, (int, float)) and has_scores and abs(total_score - declared) > 0.01:
        checker.warn("meta.total_score", f"声明满分 {declared}，但各题分值合计为 {total_score}")

    return checker


def main() -> int:
    parser = argparse.ArgumentParser(description="校验高考试卷 YAML 数据")
    parser.add_argument("paths", nargs="*", help="待校验的文件或目录，默认 data/")
    parser.add_argument("--warnings-as-errors", action="store_true")
    args = parser.parse_args()

    targets = [Path(p) for p in args.paths] or [Path("data")]
    files: list[Path] = []
    for target in targets:
        if target.is_file() and target.suffix in {".yaml", ".yml"}:
            files.append(target)
        elif target.is_dir():
            files.extend(sorted(target.rglob("*.yaml")) + sorted(target.rglob("*.yml")))
        else:
            print(f"跳过不存在的路径：{target}", file=sys.stderr)

    if not files:
        print("未找到任何 YAML 数据文件。请按 templates/paper.yaml 创建 data/<年份>/<卷别>.yaml")
        return 0

    total_errors = 0
    total_warnings = 0
    total_questions = 0
    for path in files:
        result = check_file(path)
        total_errors += len(result.errors)
        total_warnings += len(result.warnings)
        total_questions += result.questions
        for msg in result.errors:
            print(f"ERROR {msg}")
        for msg in result.warnings:
            print(f"WARN  {msg}")

    print(
        f"\n检查完成：{len(files)} 个文件，{total_questions} 道题，"
        f"{total_errors} 个错误，{total_warnings} 个警告。"
    )
    if total_errors:
        return 1
    if args.warnings_as_errors and total_warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
