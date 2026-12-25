#!/usr/bin/env python3
"""The funniest one-line excuse a guilty toaster gave for burning breakfast.

Writes exactly one line of English (<= 160 characters), in the first-person
voice of the toaster, to /output/entry.txt (falling back to a local
output/entry.txt when /output is not writable), then reads it back and
verifies the format constraints.
"""

import os
import sys

MAX_CHARS = 160

# Chosen from a 28-candidate pool (see candidates.md): one specific toaster,
# one specific petty grudge (a crumb tray never emptied since the old
# roommate moved out), and the punchline saved for the back half of the line.
LINE = (
    "Your toast is black because my crumb tray is full of your old "
    "roommate's bagel seeds, and I'm done raising his children."
)


def target_paths():
    yield "/output/entry.txt"
    yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def write_entry():
    last_error = None
    for path in target_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            return path
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
    raise last_error


def verify(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    lines = text.splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    line = lines[0]
    assert "\n" not in line and "\r" not in line, "embedded newline in line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line length {len(line)} outside 1..{MAX_CHARS}"
    )
    assert not (len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'"), (
        "line must not be wrapped in quotation marks"
    )
    assert line == LINE, "written line does not match the entry line"
    return line


def main():
    path = write_entry()
    line = verify(path)
    print(f"wrote {path}")
    print(f"chars: {len(line)}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
