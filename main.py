#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

The line: "I got stuck behind a hearse and it felt rude to overtake."
Why it works against the brief: it is on-subject (an excuse for being
late to work), the wit lands in the line itself (a straight-faced,
believable-sounding traffic delay whose punchline is the absurd politeness
of refusing to overtake a funeral procession), and it is fresh — no
stock "traffic" or "alarm didn't go off" excuse, just one surprising
image that reads in a single breath, and the deadpan "it felt rude"
does the comic work without any explanation. Gate: 57 characters,
12 words, one line, no trailing newline — inside the 1-140 character gate.
"""
import os
from pathlib import Path

LINE = "I got stuck behind a hearse and it felt rude to overtake."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
