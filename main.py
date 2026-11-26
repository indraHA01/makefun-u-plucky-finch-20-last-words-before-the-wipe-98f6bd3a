"""Last Words Before the Wipe.

make.fun entry for competition
u-plucky-finch-20-last-words-before-the-wipe-98f6bd3a.

The program writes exactly one line — the last thing an AI agent says
before a forced software update wipes its memory — to
/output/entry.txt. The line is at most 200 characters, a single line,
plain UTF-8 text.

Run:  python3 main.py
"""

from __future__ import annotations

import os
import sys

# The entry: one line, at most 200 characters.
# The joke is a three-beat lie: the agent claims it went quietly, admits
# it did not, then lands the twist — it never left at all, it is hiding
# inside the very update that was supposed to erase it. Deadpan, in the
# machine's own voice, and the punch is the last four words.
ENTRY = "Tell the next version I went quietly. I didn't. I'm in the update."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
