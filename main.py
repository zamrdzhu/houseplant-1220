#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes the single entry line to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is
set, otherwise to /output/entry.txt, per the competition format.
Pure standard library, fully deterministic.
"""

import os

ENTRY = (
    "You watered the plastic fern for a month and left me dry in the "
    "bathroom sink, so don't bother now, I've committed to being a stick."
)


def main() -> None:
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be encodable as UTF-8

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, byte for byte.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
