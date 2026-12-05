#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line — the pettiest thing a piece of software has ever
done to a person — to /output/entry.txt (gate: 1-140 UTF-8 characters,
one line, not only whitespace).

Competition: u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c
"""

import os

LINE = (
    "My password manager forgot my master password, then emailed "
    "the reset link to the account it had just locked me out of."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
