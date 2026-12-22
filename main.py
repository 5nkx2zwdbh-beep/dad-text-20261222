#!/usr/bin/env python3
"""Text From Dad (cap 160 characters).

Gemini (gemini-4-neon) candidate round 2026-12-22; the thumbs-up
idea was the keeper. Rewritten by hand: emoji explained, pride in
the middle, tire pressure as the unsolicited advice at the end,
because that is the order a dad actually texts in.
"""
import os
from pathlib import Path

# Revised by hand: 'looked low in the photo' over 'is low', and
# the emoji is spelled out because dad cannot send the real one.
LINE = ("Thumbs up (your mother showed me the emoji). Proud of the "
        "promotion. Check your tire pressure, it looked low in "
        "the photo.")


def check_line(line):
    assert "\n" not in line
    assert 1 <= len(line) <= 160, len(line)
    assert "tire pressure" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
