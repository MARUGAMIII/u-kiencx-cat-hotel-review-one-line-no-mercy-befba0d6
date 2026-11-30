#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one funny one-line hotel review a cat would leave for its human
to /output/entry.txt. Deterministic, standard library only.

v1: three departments in one line (food, bed, staff) so it reads as a
real hotel review, with the cat's verdict in the punch: a one-star stay
it has already moved into for good.
v2: punch swapped to "I am never checking out" -- a hotel-native
concept, so the joke is the contradiction itself (one star, staying
forever); trimmed "the staff" to "staff" to stay under 159 chars.
"""

import os

LINE = (
    "One star. Dinner is a tin on the floor, the bed is mine until "
    "staff climb in, and the concierge opens every door but the "
    "right one. I am never checking out."
)


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 159, "entry must be at most 159 characters"
    assert text.isascii(), "entry must be plain ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
