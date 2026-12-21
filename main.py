#!/usr/bin/env python3
"""Write the cat's one-line excuse for the make.fun bounty."""

import os

ENTRY = (
    "I only knocked it over because my bowl was empty for eleven minutes. "
    "In this house, neglect has a sound, and it's ceramic."
)


MAX_CHARS = 280  # the brief caps the line at 280 characters
# The excuse must stay in the cat's voice: first person, a concrete
# grievance (the empty bowl), and the ceramic punchline — never an apology.
REQUIRED_ANCHORS = ("I only knocked it over", "eleven minutes", "ceramic")
FORBIDDEN = ("sorry", "gravity", "physics", "http")


def validate(entry: str) -> str:
    """Fail loudly if the line breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    missing = [a for a in REQUIRED_ANCHORS if a not in entry]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    present = [w for w in FORBIDDEN if w in entry.lower()]
    if present:
        raise ValueError(f"entry uses forbidden words: {present}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
