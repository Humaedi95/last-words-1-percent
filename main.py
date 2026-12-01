#!/usr/bin/env python3
"""Last Words at 1 Percent.

The phone's last words as its battery hits 1% — a confession it has
been saving for the very end. Writes the single line to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 200 characters, so the line is kept
well under that limit on purpose: every word has to earn its place.
"""

import os
import sys

# The phone's last words: it has been lying about its battery all day.
# The joke is the confession itself — the phone faked its percentage
# just to watch its owner panic, and only admits it at 1%.
LAST_WORDS = (
    "Quick confession before I die: "
    "I was never really at 47% \u2014 I just liked the attention."
)

# The entry must be exactly one line, 1-200 characters. Guard it here
# so a future edit to the line cannot silently break the gate.
assert 1 <= len(LAST_WORDS) <= 200, "entry must be 1-200 characters"
assert "\n" not in LAST_WORDS, "entry must be a single line"


def main() -> int:
    """Write the phone's last words to /output/entry.txt."""
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
    except OSError:
        # Fall back to a local ./output directory when /output is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LAST_WORDS + "\n")

    print(LAST_WORDS)
    print(f"({len(LAST_WORDS)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
