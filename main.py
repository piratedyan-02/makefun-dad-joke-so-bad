#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One-Line Dad Joke: So Bad It's Good" ($3, https://make.fun/bounty/u-jefflie-one-line-dad-joke-so-bad-it-s-good-bb682d34), by @piratedyan-02.
Gate: at most 140 characters, one line. 126 characters. Classic emotional-baggage pun with a fresh unpacking twist, delivered deadpan for the groan.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "I told my suitcase there'd be no holiday this year — now I'm dealing with emotional baggage, and it still won't unpack itself."

def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
