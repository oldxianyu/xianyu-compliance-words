#!/usr/bin/env python3
"""Check listing copy against data/words.json.

Usage:
  python3 scripts/check.py "要检查的标题或详情"
  python3 scripts/check.py --file listing.txt
  cat listing.txt | python3 scripts/check.py -

Exit codes: 0 = no hits, 1 = hits found, 2 = usage or file error.
Matching is case-insensitive substring matching. A hit is a prompt to
review the copy, not proof that the platform will reject it.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def load_entries(words_path: Path) -> list[dict]:
    with words_path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    entries = data.get("entries")
    if not isinstance(entries, list):
        raise ValueError(f"{words_path} 缺少 entries 数组")
    return entries


def find_hits(text: str, entries: list[dict]) -> list[dict]:
    folded = text.casefold()
    hits = []
    for entry in entries:
        word = str(entry.get("word", ""))
        if word and word.casefold() in folded:
            hits.append(entry)
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="按 data/words.json 检查文案")
    parser.add_argument("text", nargs="*", help="要检查的文案；传 - 时从标准输入读取")
    parser.add_argument("--file", help="从文件读取要检查的文案")
    parser.add_argument(
        "--words",
        default=str(Path(__file__).resolve().parent.parent / "data" / "words.json"),
        help="词库 JSON 路径（默认 data/words.json）",
    )
    args = parser.parse_args(argv)

    try:
        if args.file:
            text = Path(args.file).read_text(encoding="utf-8")
        elif args.text == ["-"]:
            text = sys.stdin.read()
        elif args.text:
            text = " ".join(args.text)
        else:
            parser.error("请传入文案、--file 文件，或用 - 从标准输入读取")
        entries = load_entries(Path(args.words))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 2

    hits = find_hits(text, entries)
    if not hits:
        print("未命中词库。")
        return 0

    print(f"命中 {len(hits)} 条：")
    for entry in hits:
        confirmed = "是" if entry.get("trigger_confirmed") else "否"
        print(
            f"- [{entry.get('level', '?')}] {entry.get('word', '')}"
            f"（{entry.get('category', '')} / {entry.get('status', '')}）"
            f" → 建议替代：{entry.get('replacement', '')}"
            f"；最后核实：{entry.get('last_verified', '未记录')}"
            f"；触发原因已证实：{confirmed}"
        )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
