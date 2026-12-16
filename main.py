#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — entry program.

Writes one text message, in the voice of a bank account, to
/output/entry.txt. The account is texting its owner at 2 a.m.
right after an impulse purchase.

The joke is built from three parts the judges reward:
  * specificity — an exact time, an exact price, an exact balance;
  * the account's own weary, personal voice, not a bank alert;
  * a closing twist: the purchase was "for the vibe", and the
    vibe is about to be homeless.
"""

import os
import sys

# The one liner. Kept on a single logical line, 1-179 characters.
LINE = (
    "Hi, it's your account. At 2:11 a.m. you spent $214 on a fog "
    "machine \"for the vibe,\" so we're down to $38. Rent's Friday. "
    "The vibe will have to live in the car now."
)

MIN_CHARS = 1
MAX_CHARS = 179
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition rules before anything is written."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters; must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing space")
    if not line.isascii():
        raise ValueError("line must be plain ASCII so every "
                         "character counts the same way")


def main() -> int:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    # Read it back and confirm what landed on disk is exactly the
    # validated line, so a silent write problem can't ship.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        print("error: /output/entry.txt does not match LINE",
              file=sys.stderr)
        return 1

    print(LINE)
    print(f"({len(LINE)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
