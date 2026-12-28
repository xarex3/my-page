"""Append a single dated line to memo.md."""

from datetime import date
from pathlib import Path
import sys


def main() -> int:
    text = " ".join(sys.argv[1:]).replace("\r", " ").replace("\n", " ").strip()
    if not text:
        print("使い方: python tools\\memo.py \"一行の文\"（macOS/Linux は python3 tools/memo.py）")
        return 1

    memo_path = Path(__file__).resolve().parent.parent / "memo.md"
    line = f"- {date.today().isoformat()} {text}\n"

    with memo_path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(line)

    print(f"memo.md に追記しました: {line.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
