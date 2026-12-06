#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry program.

Writes the entry line (one original office-life joke in exactly one
sentence, 1 to 199 characters) to the grader's output directory.

Judge brief (published with the bounty, competition.yaml): a comedy
editor who has spent a decade cutting punchlines for a workplace humor
column compares jokes two at a time, most important first — (1) the
joke is plainly about office life, its meetings, inboxes, coworkers
or managers; (2) it earns a genuine laugh, with a setup that pays off
in a surprising turn rather than a flat or predictable punchline;
(3) the premise and phrasing feel original, not a familiar office
cliche or a stock joke with the nouns swapped; (4) the joke is clear
on one read: setup, turn and punchline all fit in a single sentence a
stranger can follow; (5) every word pulls toward the laugh, and a
shorter, sharper line beats a padded version of the same idea.
Length for its own sake does not count.

Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last
Slice and Green Checks leaderboards): the lines that beat ours share
three traits — (1) ONE concrete, specific detail does all the work
(a dibs note from a roommate long gone; a runner checking an empty
folder since March; verify_all(), a tool that does not exist);
(2) the punch is a reveal delivered BY the detail itself, never an
abstract label that explains the joke; (3) tight scenes anchored by a
number or time. This entry's punch is a concrete double beat — the
printer "jams less and never asks for feedback" — not a summary label.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 199 characters.
"""

import os
import stat

ENTRY_LINE = (
    "I asked my manager for a raise and he promoted the printer "
    "instead — it jams less and never asks for feedback."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 199:
        raise ValueError("entry line is %d characters, over the 199 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    if os.path.getsize(path) != len((line + "\n").encode("utf-8")):
        raise ValueError("entry.txt size mismatch after write")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify the grader can read it: the world-readable bit must be set.
    if not os.stat(path).st_mode & stat.S_IROTH:
        raise ValueError("entry.txt is not world-readable")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
