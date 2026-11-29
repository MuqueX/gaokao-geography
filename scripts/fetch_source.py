#!/usr/bin/env python3
"""把来源文件归档到 papers/<年份>/<卷别>/sources/，并写访问记录。

设计原则：先落盘证据，再写 YAML。脚本只做“下载 + 记录”，不改试卷数据。

用法：
    python3 scripts/fetch_source.py 2024 "浙江卷（6月）" https://example.com/a.pdf \
        --title "来源页面标题" --domain example.com --used-for 题干

    # 只登记文本摘录（无文件可下载时）
    python3 scripts/fetch_source.py 2024 "浙江卷（6月）" https://example.com/page \
        --text-file ./page.txt --domain example.com

归档规则：
    * PDF / 图片按原扩展名保存为 <domain>-<序号>.<ext>，不改内容；
    * 网页文本保存为 <domain>.txt，首行写 URL 与访问日期；
    * 每次调用都会在 sources/SOURCES.md 追加一行。
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)
MAGIC = {
    b"%PDF": ".pdf",
    b"\x89PNG": ".png",
    b"\xff\xd8\xff": ".jpg",
    b"GIF8": ".gif",
}


def registrable(host: str) -> str:
    parts = [p for p in host.lower().removeprefix("www.").split(".") if p]
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def sniff(path: Path) -> str:
    with path.open("rb") as handle:
        head = handle.read(8)
    for magic, ext in MAGIC.items():
        if head.startswith(magic):
            return ext
    return ".bin"


def download(url: str, dest: Path) -> None:
    result = subprocess.run(
        ["curl", "-sSL", "--fail", "-m", "120", "-A", UA, "-o", str(dest), url],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"下载失败：{url}\n{result.stderr.strip()}")


def append_record(dest_dir: Path, line: str) -> None:
    record = dest_dir / "SOURCES.md"
    if not record.exists():
        record.write_text(
            "# 来源归档记录\n\n| 访问日期 | 域名 | 标题 | 用途 | 文件 | URL |\n"
            "| --- | --- | --- | --- | --- | --- |\n",
            encoding="utf-8",
        )
    with record.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="归档试卷来源文件")
    parser.add_argument("year", help="年份，如 2024")
    parser.add_argument("paper", help="卷别，如 浙江卷（6月）")
    parser.add_argument("url", help="来源链接")
    parser.add_argument("--title", default="", help="来源页面标题")
    parser.add_argument("--domain", default="", help="注册域名，缺省从 URL 推断")
    parser.add_argument("--used-for", default="题干", help="用途：题干/答案/解析/图")
    parser.add_argument("--text-file", help="已有网页文本文件；给出时按文本归档")
    parser.add_argument("--note", default="", help="补充说明")
    args = parser.parse_args()

    dest = ROOT / "papers" / args.year / args.paper / "sources"
    dest.mkdir(parents=True, exist_ok=True)
    domain = args.domain.strip() or registrable(urlparse(args.url).hostname or "unknown")
    today = dt.date.today().isoformat()

    if args.text_file:
        text_path = Path(args.text_file)
        body = text_path.read_text(encoding="utf-8", errors="ignore")
        target = dest / f"{domain}.txt"
        target.write_text(f"{args.url}\n访问日期：{today}\n\n{body}", encoding="utf-8")
        size = target.stat().st_size
        digest = hashlib.sha256(target.read_bytes()).hexdigest()[:12]
        print(f"已保存文本 {target.relative_to(ROOT)}（{size} B，sha256:{digest}）")
        append_record(
            dest,
            f"| {today} | {domain} | {args.title or '—'} | {args.used_for} "
            f"| [{target.name}]({target.name}) | {args.url} |",
        )
        return 0

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        download(args.url, tmp_path)
        ext = sniff(tmp_path)
        if ext == ".bin":
            suffix = Path(urlparse(args.url).path).suffix.lower()
            ext = suffix if suffix in {".pdf", ".doc", ".docx", ".zip"} else ".bin"
        index = 1
        while (dest / f"{domain}-{index}{ext}").exists():
            index += 1
        target = dest / f"{domain}-{index}{ext}"
        shutil.move(str(tmp_path), target)
    finally:
        tmp_path.unlink(missing_ok=True)

    digest = hashlib.sha256(target.read_bytes()).hexdigest()[:12]
    print(f"已保存 {target.relative_to(ROOT)}（{target.stat().st_size} B，sha256:{digest}）")
    append_record(
        dest,
        f"| {today} | {domain} | {args.title or '—'} | {args.used_for} "
        f"| [{target.name}]({target.name}) | {args.url} |",
    )
    if args.note:
        append_record(dest, f"\n> {args.note}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
