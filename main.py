#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired.

The expired-session notice, rewritten as one line that hurts.
Writes the line to /output/entry.txt and prints it to stdout.
Standard library only; no input, no network, no side effects
beyond the single output file.
"""

import os

ENTRY = (
    "Your session expired. "
    "Your unsaved work evaporated, "
    "your password is a stranger now, "
    "and the login screen is the only thing left "
    "that still recognizes you."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return ENTRY


def main() -> None:
    line = write_entry()
    print(line)


if __name__ == "__main__":
    main()
