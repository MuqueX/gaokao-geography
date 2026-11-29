#!/usr/bin/env python3
"""对照 plan/papers.csv 统计采集进度，生成 docs/COVERAGE.md。

plan/papers.csv 是“应收清单”，data/ 是“实收数据”。两者对不上时以 data/ 为准，
本脚本只做差集统计，不修改任何试卷数据。

用法：
    python3 scripts/coverage.py            # 生成 docs/COVERAGE.md
    python3 scripts/coverage.py --check    # 仅检查文件是否为最新（CI 使用）
    python3 scripts/coverage.py --missing  # 额外打印缺口清单
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLAN_FILE = ROOT / "plan" / "papers.csv"
DATA_DIR = ROOT / "data"
OUT_FILE = ROOT / "docs" / "COVERAGE.md"


def load_plan() -> list[dict]:
    if not PLAN_FILE.exists():
        return []
    with PLAN_FILE.open(encoding="utf-8") as handle:
        return [row for row in csv.DictReader(handle) if row.get("paper")]


def load_collected() -> dict[tuple[int, str], dict]:
    collected: dict[tuple[int, str], dict] = {}
    for path in sorted(DATA_DIR.rglob("*.yaml")) + sorted(DATA_DIR.rglob("*.yml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except (yaml.YAMLError, OSError):
            continue
        meta = data.get("meta") or {}
        year = meta.get("year")
        paper = str(meta.get("paper") or path.stem)
        if not isinstance(year, int):
            continue
        verification = data.get("verification") or {}
        collected[(year, paper)] = {
            "path": path.relative_to(ROOT).as_posix(),
            "verified": str(verification.get("status") or "—") == "verified",
            "completeness": str(meta.get("completeness") or "—"),
        }
    return collected


def is_year(value: str) -> bool:
    return value.isdigit() and len(value) == 4


def is_void(row: dict) -> bool:
    """已核实不存在的卷种（如 2024 全国乙卷）不计入应收分母。"""
    return "【已核实不存在】" in (row.get("note") or "")


def render(plan: list[dict], collected: dict[tuple[int, str], dict]) -> str:
    rows = [r for r in plan if is_year(r["year"]) and not is_void(r)]
    void_rows = [r for r in plan if is_void(r)]
    batch_rows = [r for r in plan if not is_year(r["year"])]
    hit = [(r, collected[(int(r["year"]), r["paper"])]) for r in rows
           if (int(r["year"]), r["paper"]) in collected]

    total = len(rows)
    done = len(hit)
    verified = sum(1 for _, c in hit if c["verified"])
    rate = f"{done / total * 100:.1f}%" if total else "—"

    by_year: dict[int, list[dict]] = defaultdict(list)
    for row in rows:
        by_year[int(row["year"])].append(row)
    by_priority = Counter(r["priority"] for r in rows)
    done_priority = Counter(r["priority"] for r, _ in hit)
    by_kind: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_kind[row["kind"]].append(row)

    lines = [
        "# 采集覆盖率",
        "",
        "> 本文件由 `scripts/coverage.py` 依据 `plan/papers.csv` 与 `data/` 自动生成，请勿手动编辑。",
        "> `plan/papers.csv` 是应收清单（目标），`data/` 是实收数据（事实）。",
        "",
        "## 总览",
        "",
        "| 指标 | 数值 |",
        "| --- | --- |",
        f"| 清单内试卷（含场次） | {total} |",
        f"| 已收录 | {done} |",
        f"| 覆盖率 | {rate} |",
        f"| 已收录且双源验证通过 | {verified} |",
        f"| 历史批次（未逐卷枚举） | {len(batch_rows)} 组 |",
        f"| 已核实不存在（不计入分母） | {len(void_rows)} |",
        "",
        "## 按优先级",
        "",
        "| 优先级 | 含义 | 计划 | 已收录 |",
        "| --- | --- | --- | --- |",
        "| P0 | 浙江全部场次（本库当前重点） | "
        f"{by_priority.get('P0', 0)} | {done_priority.get('P0', 0)} |",
        "| P1 | 2017 年至今其他省市卷 | "
        f"{by_priority.get('P1', 0)} | {done_priority.get('P1', 0)} |",
        "| P2 | 2015—2016 年 | "
        f"{by_priority.get('P2', 0)} | {done_priority.get('P2', 0)} |",
        "| P3 | 2014 年及以前 | "
        f"{by_priority.get('P3', 0)} | {done_priority.get('P3', 0)} |",
        "",
        "## 按类型",
        "",
        "| 类型 | 计划 | 已收录 |",
        "| --- | --- | --- |",
    ]
    for kind, items in sorted(by_kind.items(), key=lambda kv: -len(kv[1])):
        got = sum(1 for r in items if (int(r["year"]), r["paper"]) in collected)
        lines.append(f"| {kind} | {len(items)} | {got} |")

    lines += [
        "",
        "## 逐年进度",
        "",
        "| 年份 | 计划 | 已收录 | 缺口 |",
        "| --- | --- | --- | --- |",
    ]
    for year in sorted(by_year, reverse=True):
        items = by_year[year]
        got = sum(1 for r in items if (year, r["paper"]) in collected)
        missing = len(items) - got
        lines.append(f"| {year} | {len(items)} | {got} | {missing} |")

    lines += ["", "## 已收录明细", ""]
    if hit:
        lines += ["| 年份 | 卷别 | 地区 | 完整性 | 双源验证 | 文件 |", "| --- | --- | --- | --- | --- | --- |"]
        for row, info in sorted(hit, key=lambda x: (-int(x[0]["year"]), x[0]["paper"])):
            lines.append(
                f"| {row['year']} | {row['paper']} | {row['region']} | {info['completeness']} "
                f"| {'✅' if info['verified'] else '—'} | [{info['path']}](../{info['path']}) |"
            )
    else:
        lines.append("暂无已收录试卷。")

    lines += ["", "## 下一批建议", ""]
    gap = [r for r in rows if (int(r["year"]), r["paper"]) not in collected]
    gap.sort(key=lambda r: ({"P0": 0, "P1": 1, "P2": 2, "P3": 3}.get(r["priority"], 9),
                            -int(r["year"]), r["paper"]))
    for row in gap[:12]:
        lines.append(f"- {row['year']} {row['paper']}（{row['region']}，{row['priority']}）")
    if not gap:
        lines.append("- 清单内试卷已全部覆盖，可扩充 `plan/papers.csv`。")

    lines += [
        "",
        "## 说明",
        "",
        "1. 覆盖率只统计 `plan/papers.csv` 中已逐卷列出的条目；1977—2014 年仍是批次行，未计入分母。",
        "2. 「已收录」不等于「已核验」：双源验证结论请看各试卷 `verification.status` 与 [VERIFICATION.md](VERIFICATION.md)。",
        "3. 新增试卷后请同时更新 `plan/papers.csv`（若为新卷别）与本表。",
        "4. note 含「【已核实不存在】」的卷种（如 2024 全国乙卷，已并入甲卷）为除外项，不计入分母与缺口；证据见对应 papers 目录 README。",
        "",
    ]
    if void_rows:
        lines += ["", "## 已核实不存在的卷种（除外项）", ""]
        for row in void_rows:
            lines.append(f"- {row['year']} {row['paper']}（{row['region']}）：{(row.get('note') or '').strip()}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="统计真题采集覆盖率")
    parser.add_argument("--check", action="store_true", help="仅检查 COVERAGE.md 是否最新")
    parser.add_argument("--missing", action="store_true", help="打印缺口清单")
    args = parser.parse_args()

    plan = load_plan()
    collected = load_collected()
    content = render(plan, collected)

    if args.missing:
        for row in plan:
            if is_year(row["year"]) and not is_void(row) and (int(row["year"]), row["paper"]) not in collected:
                print(f"{row['year']}\t{row['paper']}\t{row['region']}\t{row['priority']}")
        return 0

    if args.check:
        existing = OUT_FILE.read_text(encoding="utf-8") if OUT_FILE.exists() else ""
        if existing != content:
            print("docs/COVERAGE.md 不是最新，请运行 python3 scripts/coverage.py 后提交。")
            return 1
        print("docs/COVERAGE.md 已是最新。")
        return 0

    OUT_FILE.write_text(content, encoding="utf-8")
    print(f"已写入 {OUT_FILE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
