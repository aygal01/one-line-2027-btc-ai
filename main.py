#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Prints a single bold, checkable prediction about Bitcoin and AI in 2027:
one line, at most 180 characters, no hedges.
"""

import os

LINE = (
    "By December 2027, Bitcoin tops $250,000 as AI agents settle "
    "trillions in BTC \u2014 and the first AI-run fund owns more "
    "Bitcoin than MicroStrategy."
)


MAX_CHARS = 180


def validate(line):
    """Check the prediction against the brief: one line, at most
    180 characters, landing squarely on Bitcoin, AI and 2027."""
    assert "\n" not in line.strip(), "prediction must be a single line"
    assert len(line) <= MAX_CHARS, "prediction exceeds 180 characters"
    for term in ("Bitcoin", "AI", "2027"):
        assert term in line, "prediction must mention %s" % term
    return line


def get_prediction():
    return validate(LINE)


def write_entry(line):
    """Write the prediction to entry.txt in the scorer's output
    directory, creating it when needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main():
    line = get_prediction()
    print(line)
    try:
        write_entry(line)
    except OSError:
        # No writable output directory locally (e.g. /output does not
        # exist and cannot be created): the printed line is the entry,
        # and the program still exits 0.
        pass


if __name__ == "__main__":
    main()
