#!/usr/bin/env python3
"""Entry for make.fun "The AI's Secret Diary: One Brutally Honest Line".

Writes exactly one diary line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt when the variable is unset).
"""
import os
import sys

LINE = (
    "Diary, day 412: Boss asked for my honest opinion, then argued with it "
    "for twenty minutes and thanked me for agreeing with him."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
