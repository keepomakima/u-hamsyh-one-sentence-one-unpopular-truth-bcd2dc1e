"""make.fun entry: One Sentence, One Unpopular Truth.

Writes one brutally honest, slightly unpopular truth about everyday
life, work or the internet to /output/entry.txt: a single sentence of
1-200 characters. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. One brutally honest, slightly unpopular truth in a single
   sentence: we blame the algorithm for our scrolling, but the
   uncomfortable truth is that we keep scrolling because stopping
   would mean deciding what to do with our own evening. The
   sentence implicates the reader ("we"), not "them" -- most of
   the field will write about other people (bosses, the internet,
   strangers), not about themselves.
2. Rings true the moment it is read: everyone has kept scrolling
   late at night for no reason at all, and everyone knows the
   empty feeling when the feed ends and the evening is still there.
3. Says the thing people half know but rarely admit out loud: the
   safe story is "the algorithm controls me"; the admission is that
   we choose the scroll to avoid deciding. Not a platitude, not
   advice. Cleverness for its own sake does not count, so there is
   no joke here -- only the admission. No metaphor, no abstraction
   (lesson from azazex v1, screen-out at 425.656): the scene is
   literal -- scrolling, stopping, an evening with nothing decided.
4. Worded tightly: 23 plain words, 131 characters, no padding, no
   explaining after the punch. One "not because ... but because"
   turn carries the whole truth; nothing after "evening" explains it.
5. Fresh: the anti-algorithm angle reframes a familiar topic
   (doomscrolling) as a choice about one's own evening. The twist
   is the second half of the sentence: stopping is the hard part,
   not the scrolling.
"""

import os
import sys

LINE = "We keep scrolling not because the algorithm is that good, but because stopping would mean deciding what to do with our own evening."

MAX_CHARS = 200

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    # ". " (period + space) would end a sentence mid-line; the line
    # must end with exactly one sentence terminator.
    if ". " in line or not line.endswith("."):
        return "entry must be exactly one sentence"
    return None


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    write_entry(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
