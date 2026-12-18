#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 180 characters that is
not only white space. This program keeps the whole joke in one constant,
validates it against that gate before writing anything, and fails loudly
instead of emitting a line the judge would never see.
"""

import os
import sys

# The line itself: three beats in one arc. Dad counts ten grapes like a
# dose of medicine, eats eleven, then shakes the bag level so the count
# cannot be checked -- "audit" reframes the snack as a cover-up. It won
# the internal two-way duel tournament and beat all three field mocks
# (cheesecake sliver, nightlight/restraining order, diet tomorrow) in
# both orders.
LINE = (
    "Fourth opening at 2 AM: Dad counted ten grapes like medicine, "
    "ate eleven, then shook the bag level to defeat the audit."
)

MAX_CHARS = 180
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def validate(line):
    """Return the line unchanged, or raise ValueError naming the defect."""
    if not isinstance(line, str):
        raise ValueError("entry line must be text")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters; the cap is %d"
            % (len(line), MAX_CHARS)
        )
    if "2 AM" not in line:
        raise ValueError("entry line must name the 2 AM premise")
    if "Fourth" not in line:
        raise ValueError("entry line must name the fourth opening")
    if not line.endswith("."):
        raise ValueError("entry line must end as one sentence")
    return line


def output_path():
    """Resolve where entry.txt goes, honouring a local test override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(folder, OUTPUT_NAME)


def write_entry(line, path):
    """Write the validated line plus one trailing newline, as UTF-8."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return path


def main():
    try:
        line = validate(LINE)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(line, output_path())
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
