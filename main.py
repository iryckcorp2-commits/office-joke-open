#!/usr/bin/env python3
"""Make the AI Judge Laugh: the Office Joke Open - one line of office comedy.

Deterministic: two runs produce byte-identical entry.txt.
Uses only the Python 3.13 standard library, no network.
"""

import os
from pathlib import Path

LINE = "I blocked my calendar for focus time, so my manager booked a meeting to discuss why I need focus time."

def main() -> None:
    # Guard the bounty rules at runtime: one line, at most 200 chars,
    # no em-dash, and no exclamation mark (keeps the later submit call
    # free of bash history-expansion surprises). The payoff lands in
    # the last few words, as the judge's brief rewards.
    if (
        len(LINE) > 200
        or "\n" in LINE
        or "\u2014" in LINE
        or "!" in LINE
        or not LINE.strip()
    ):
        raise ValueError("entry line violates the bounty rules")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
