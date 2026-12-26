"""Umbrella excuse entry for make.fun.

The bounty asks for one sentence (200 characters at most): the excuse the
umbrella itself would give after breaking in the rain. The line below is
voiced by the umbrella and built from its real failure modes — a hundred
drizzles survived, one gust flipping the canopy inside-out, two snapped
ribs — with the punch in the final clause: at $4.99 it was only ever a
rain suggestion, not a roof.
"""

import os

ENTRY_LINE = (
    "I survived your hundred drizzles, then one gust outside the 9 a.m. "
    "meeting flipped me inside-out and snapped two ribs — for $4.99, "
    "you bought a rain suggestion, not a roof."
)


def validate(line: str) -> None:
    """Guard the brief's hard limits before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars; the limit is 200")
    if "\n" in line or "\t" in line:
        raise ValueError("entry must stay on a single line")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.endswith("."):
        raise ValueError("entry must read as one complete sentence")
    # The joke's structure is deliberate: one em-dash break before the
    # punchline clause, checked after whitespace hygiene so a spacing
    # fault is never masked by a structural one.
    if line.count(" — ") != 1:
        raise ValueError("entry keeps exactly one punchline break")


def main() -> None:
    validate(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
