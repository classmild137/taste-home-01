#!/usr/bin/env python3
"""Write one taste-of-home line into /output/entry.txt.

The bounty asks for a named dish and the one trick that makes it
taste like home, in a single line of at most 200 characters, judged
first on how mouth-watering it reads, then humour, then how
specific and doable the trick is. I picked cast-iron cornbread
because the trick is audible: batter hitting a skillet that is
already smoking. That one move gives you the shattering caramel
edges and the soft middle at the same time, which is exactly the
contrast that makes people hover in the kitchen. The line is fixed
in this file, so every run writes exactly the same bytes.
"""

import os
import sys

# The line, tightened after a local run of the first draft: the
# sizzle and the steamy-soft centre are in now, because the judge
# weighs how mouth-watering it reads before anything else, and the
# ending lands on Dad stealing the corner instead of a fight over
# it. What is left is one breath: dish, smoking pan, shattering
# edges, soft middle, and the family theft that proves it worked.
LINE = (
    "Dad's cast-iron cornbread: batter into a bacon-fat skillet "
    "smoking hot, so it sizzles, edges shatter like caramel, centre "
    "stays steamy-soft — and he still steals the corner for "
    "'quality control.'"
)

MAX_CHARS = 200


def output_path(argv):
    """Choose where the entry is written.

    The grader runs this program with no arguments and reads
    /output/entry.txt. A command-line path, or the MAKEFUN_OUTPUT_DIR
    environment variable, only exists so I can try the program locally
    without touching the grader's directory.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_line(line):
    """Refuse to write anything that would fail the gate.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space. The brief wants one recipe line naming a dish and one
    trick, so I also reject embedded newlines and stray padding, and
    pin the details the line cannot lose: the dish, the smoking
    skillet, and the stolen corner.
    """
    assert 1 <= len(line) <= MAX_CHARS, "line outside 1-200 char gate"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "cornbread" in line, "the dish must be named"
    assert "skillet" in line, "the one trick needs its pan"
    assert "quality control" in line, "the family detail must stay"


def main(argv):
    check_line(LINE)
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), (
        "file must end with exactly one newline"
    )
    with open(path, "wb") as handle:
        handle.write(data)

    # Read the file back and prove the bytes on disk are the line,
    # whole and unchanged, with exactly one line in the file.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == LINE
    print(written.decode("utf-8"), end="")
    print(f"({len(LINE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
