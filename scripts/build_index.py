#!/usr/bin/env python3
"""扫描 data/ 目录并生成 INDEX.md 收录索引。

用法：
    python3 scripts/build_index.py           # 生成 / 更新 INDEX.md
    python3 scripts/build_index.py --check   # 只检查 INDEX.md 是否最新（CI 使用）
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
INDEX_FILE = ROOT / "INDEX.md"


def iter_leaves(questions):
    for q in questions or []:
        if not isinstance(q, dict):
            continue
        subs = q.get("sub_questions")
        if subs:
            yield from iter_leaves(subs)
        else:
            yield q


def collect() -> tuple[list[dict], dict[str, list[int]]]:
    papers: list[dict] = []
    regions: dict[str, list[int]] = {}

    for path in sorted(DATA_DIR.rglob("*.yaml")) + sorted(DATA_DIR.rglob("*.yml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except (yaml.YAMLError, OSError) as exc:
            print(f"WARN 无法解析 {path}：{exc}", file=sys.stderr)
            continue
        meta = data.get("meta") or {}
        leaves = [
            leaf
            for section in data.get("sections") or []
            if isinstance(section, dict)
            for leaf in iter_leaves(section.get("questions"))
        ]
        stats = {"found": 0, "not_found": 0, "pending": 0, "not_applicable": 0}
        for leaf in leaves:
            status = leaf.get("rubric_status")
            if status in stats:
                stats[status] += 1
        verification = data.get("verification") or meta.get("verification")
        verify_status = (
            str(verification.get("status")) if isinstance(verification, dict) else "—"
        )
        source_count = (
            len(verification.get("sources") or []) if isinstance(verification, dict) else 0
        )
        year = meta.get("year")
        region = str(meta.get("region") or "未知")
        record = {
            "year": year if isinstance(year, int) else 0,
            "paper": str(meta.get("paper") or path.stem),
            "region": region,
            "questions": len(leaves),
            "verified": sum(1 for leaf in leaves if leaf.get("verified") is True),
            "stats": stats,
            "verify_status": verify_status,
            "source_count": source_count,
            "path": path.relative_to(ROOT).as_posix(),
        }
        papers.append(record)
        regions.setdefault(region, [])
        if record["year"] and record["year"] not in regions[region]:
            regions[region].append(record["year"])

    papers.sort(key=lambda p: (-p["year"], p["region"], p["paper"]))
    return papers, regions


def render(papers: list[dict], regions: dict[str, list[int]]) -> str:
    years = sorted({p["year"] for p in papers if p["year"]})
    total_questions = sum(p["questions"] for p in papers)
    found = sum(p["stats"]["found"] for p in papers)
    not_found = sum(p["stats"]["not_found"] for p in papers)
    pending = sum(p["stats"]["pending"] for p in papers)
    verified = sum(p["verified"] for p in papers)
    dual_verified = sum(1 for p in papers if p["verify_status"] == "verified")

    lines = [
        "# 收录索引",
        "",
        "> 本文件由 `scripts/build_index.py` 自动生成，请勿手动编辑。",
        "> 运行 `python3 scripts/build_index.py` 可重新生成本表。",
        "",
        "## 总览",
        "",
        "| 指标 | 数值 |",
        "| --- | --- |",
        f"| 试卷总数 | {len(papers)} |",
        f"| 双源验证通过 | {dual_verified} |",
        f"| 覆盖年份数 | {len(years)} |",
        f"| 覆盖地区数 | {len(regions)} |",
        f"| 题目总数（含小问） | {total_questions} |",
        f"| 评分细则已收录 | {found} |",
        f"| 评分细则明确缺失 | {not_found} |",
        f"| 评分细则待核查 | {pending} |",
        f"| 已逐字核验题目 | {verified} |",
        "",
    ]

    if not papers:
        lines += [
            "## 当前状态",
            "",
            "暂无已录入的试卷数据。仓库已完成规范、模板与校验工具，可按以下步骤开始录入：",
            "",
            "```bash",
            "cp templates/paper.yaml data/2024/全国甲卷.yaml",
            "python3 scripts/validate.py",
            "python3 scripts/build_index.py",
            "```",
            "",
            "录入要求见 [CONTRIBUTING.md](CONTRIBUTING.md)，字段说明见 [docs/DATA_SPEC.md](docs/DATA_SPEC.md)。",
            "",
        ]
        return "\n".join(lines)

    lines += ["## 地区覆盖", "", "| 地区 | 试卷数 | 覆盖年份 |", "| --- | --- | --- |"]
    for region in sorted(regions, key=lambda r: (-len(regions[r]), r)):
        year_text = "、".join(str(y) for y in sorted(regions[region])) or "—"
        count = sum(1 for p in papers if p["region"] == region)
        lines.append(f"| {region} | {count} | {year_text} |")

    lines += [
        "",
        "## 试卷清单",
        "",
        "| 年份 | 卷别 | 地区 | 题目数 | 评分细则（已收/缺失/待核查） | 已核验 | 双源验证 | 来源数 | 文件 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for p in papers:
        s = p["stats"]
        lines.append(
            f"| {p['year'] or '—'} | {p['paper']} | {p['region']} | {p['questions']} "
            f"| {s['found']}/{s['not_found']}/{s['pending']} | {p['verified']} "
            f"| {p['verify_status']} | {p['source_count']} "
            f"| [{p['path']}]({p['path']}) |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 INDEX.md 收录索引")
    parser.add_argument("--check", action="store_true", help="仅检查索引是否最新")
    args = parser.parse_args()

    content = render(*collect())
    if args.check:
        existing = INDEX_FILE.read_text(encoding="utf-8") if INDEX_FILE.exists() else ""
        if existing != content:
            print("INDEX.md 不是最新，请运行 python3 scripts/build_index.py 后提交。")
            return 1
        print("INDEX.md 已是最新。")
        return 0

    INDEX_FILE.write_text(content, encoding="utf-8")
    print(f"已写入 {INDEX_FILE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
