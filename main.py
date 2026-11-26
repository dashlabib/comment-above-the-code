#!/usr/bin/env python3
"""The Comment Above the Code.

Writes a single line, at most 200 characters, as if it were the comment
a developer left above fragile production code: the kind of line that is
funny because it is true.
"""

import os
import sys

# The line: the tests and the code are wrong in exactly the same way,
# so "fixing" either one breaks the other. Tightened on revision:
# "only" added nothing, so it goes — every word has to earn its place.
LINE = (
    "This function is correct because the tests are wrong "
    "in the same way \u2014 fix one and you break both."
)


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise SystemExit("entry is blank")

    data = text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "wb") as f:
            f.write(data)
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)

    # Read back and verify the file is byte-identical to stdout.
    with open(path, "rb") as f:
        stored = f.read()
    if stored != data:
        raise SystemExit("verification failed: entry.txt != stdout")

    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
