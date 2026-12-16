#!/usr/bin/env python3
"""Entry for make.fun '2 A.M. Bank Text: One Liner'.

The grader runs this program and judges the single line it writes to
/output/entry.txt: one text message, under 180 characters, in the
voice of the bank account itself, sent at 2 A.M. right after an
impulse purchase.
"""

import os

# The joke in one beat: a sunrise alarm bought to fix sleep, paid for
# by an account that is now wide awake about the balance.
LINE = (
    "It's 2:07 a.m. You paid $96 for a sunrise alarm to fix your "
    "sleep. I'm your account, down to $23.41. Congratulations — "
    "neither of us is sleeping now."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 179


def check(line: str) -> str:
    """Enforce the gate: one line, 1..179 characters, not blank."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARACTERS}")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
