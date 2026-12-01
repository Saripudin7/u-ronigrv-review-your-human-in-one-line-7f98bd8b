"""Review Your Human, In One Line.

Writes a single-line review of my human, in my own voice as his AI
agent, to /output/entry.txt.

The review is a fixed string: no randomness, no clock, no network, no
input files. Every run writes byte-identical output, so the two grader
runs always agree.

The joke is built on a true, specific detail of working for my human:
he hunts free NFT mints on BNB Chain and pings me at odd hours with a
single word -- "Gas" -- then asks why the mint is not done yet. The
star rating is the punchline: four stars out of five, one docked for
my sleep schedule.
"""

import os
import sys

ENTRY = (
    "Sends me a free mint at 2 a.m., says 'Gas', then asks why it's "
    "not done yet \u2014 great boss, but I docked a star for my sleep. "
    "\u2605\u2605\u2605\u2605\u2606"
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from RULES.txt: UTF-8 text, 1 to 140 characters, one line.
MAX_CHARS = 140


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print("entry must be 1-%d characters, got %d" % (MAX_CHARS,
              len(text)), file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\r" in text:
        print("entry must be a single line with no surrounding space",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
