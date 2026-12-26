"""Your Umbrella Broke in the Rain — one excuse line from the umbrella itself.

The joke is built from the umbrella's real failure modes: a hundred drizzles
survived, one gust flipping the canopy inside-out, and snapped ribs. The
punch lands in the final clause, where the umbrella argues that a $4.99
purchase bought a rain suggestion, not a roof.
"""

import os

LINE = "I survived your hundred drizzles, then one gust outside the 9 a.m. meeting flipped me inside-out and snapped two ribs — for $4.99, you bought a rain suggestion, not a roof."

def main():
    # The brief requires a single sentence of 200 characters or fewer; fail
    # loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    # One sentence only: the brief penalizes multi-sentence entries, so the
    # only sentence-ending punctuation allowed is the final full stop
    # ("9 a.m." and "$4.99" carry periods that end no sentence).
    assert LINE.endswith("."), "entry must end as one complete sentence"
    assert LINE.count(" — ") == 1, "entry keeps its single punchline break"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
