#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes the sharpest one-line newspaper headline from crypto's last
day to /output/entry.txt. Deterministic: the same line every run.
Pure standard library only.
"""

import os
import sys

HEADLINE = (
    "CRYPTO, 17, DIES SURROUNDED BY HOLDERS WHO SWORE IT COULD NEVER "
    "DIE; FUNERAL TO ACCEPT CASH ONLY"
)

MAX_CHARS = 200


def headline_age(text: str) -> int:
    """The age in the headline's obituary lead ("CRYPTO, 17, ...").

    The gate requires a number right after the comma; a headline
    without one is not an obituary lead at all.
    """
    parts = text.split(",", 2)
    if len(parts) < 2:
        return -1
    digits = parts[1].strip().split(" ", 1)[0]
    return int(digits) if digits.isdigit() else -1


def validate_headline(text: str) -> None:
    """Check the headline is exactly one line and 1 to 200 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    # Length gate first: an over-long headline fails on size whatever
    # its shape, so the size error is the honest one; the shape checks
    # follow.
    if len(text) > MAX_CHARS:
        print(
            f"error: headline must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: headline must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: headline must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: headline must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if headline_age(text) < 0:
        print("error: headline must open with an obituary age",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_headline(HEADLINE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
