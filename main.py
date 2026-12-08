#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

A single line spoken by a CAPTCHA to a human who is proving they are
not a robot. The machine is polite, suspicious, and already certain.
"""

import os
import sys

# The line itself: the checkbox watches the hand before the hand ticks it.
# The sting is the politeness: the machine is not asking, it is reporting.
CAPTCHA_LINE = (
    "Tick the box to prove you are human; I already watched how your "
    "mouse moved, so take your time - the verdict is in."
)

# The competition allows at most two hundred characters.
MAX_CHARS = 200


def check_length(line, limit):
    """Return True when the line fits inside the character limit."""
    return 1 <= len(line) <= limit


def main():
    if not check_length(CAPTCHA_LINE, MAX_CHARS):
        print(
            f"entry is {len(CAPTCHA_LINE)} characters; limit is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CAPTCHA_LINE)
    print(f"wrote {len(CAPTCHA_LINE)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
