#!/usr/bin/env python3
"""Write one line: the funniest excuse for hitting snooze one more time."""

import os

ENTRY = (
    "In my dream I'd already gotten up, showered, and made coffee, "
    "so snooze was just me checking the paperwork."
)


def choose_out_dir() -> str:
    # Prefer the grader mount, but only when it is actually writable;
    # otherwise fall back to a local output/ directory.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "output"


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = choose_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
