#!/usr/bin/env python3
"""Missing: Last-Night You.

A one-line entry for the make.fun bounty asking for the funniest
text an alarm clock sends after the fifth snooze. The clock has
given up ringing and started filing paperwork instead.
"""

import os

LINE = (
    "Fifth snooze. Last-night you laid out gym clothes like a "
    "promise; I'm now filing that optimist as missing."
)

MAX_CHARS = 139


def output_path():
    """Return /output/entry.txt when usable, else a local file."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1-139 chars"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()
