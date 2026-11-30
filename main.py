#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

A cat reviews its human as if rating a hotel stay: the human is the
concierge, the bed and the tuna are the room service, and the complaint
is unmistakably feline.

The line (one twist only, rule 373): the stay is nearly perfect -- warm
bed, tuna at 6 a.m. sharp -- until the concierge rolls out a yoga mat
right in the middle of the guest's sunbeam, the one thing a cat
actually booked the room for. Punch word "sunbeam" lands last
(rule 413); setup is one breath; concrete beats clever (rule 444) --
a warm bed, tuna, a yoga mat, a sunbeam, not an abstract complaint.
Never explains the joke (rule 379); no borrowed catchphrase
(rule 380); avoids the saturated cat-joke angles the judge brief
names -- no knocked glass, no 3am feeding, no cardboard box
(rules 406/408).

Writes /output/entry.txt (UTF-8, 1-159 chars, one line).
"""

import os

LINE = (
    "Four stars: warm bed, tuna at 6 a.m., but the concierge "
    "rolled out a yoga mat in my sunbeam."
)

# Cliches the judge brief says every cat joke reaches for.
CLICHES = ("glass", "3am", "3 a.m.", "cardboard", "knocked")


def self_check(line: str) -> None:
    assert line.strip(), "entry is blank"
    assert line == line.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 159, f"entry is {len(line)} chars, gate is 1-159"
    assert 75 <= len(line) <= 120, (
        f"entry is {len(line)} chars, winning one-liners run 75-120 (rule 413)"
    )
    assert "stars" in line, "hotel-review rating missing"
    assert "6 a.m." in line, "concrete time detail missing (rule 444)"
    assert line.rstrip(".").endswith("sunbeam"), "punch word must land last"
    lowered = line.lower()
    for cliche in CLICHES:
        assert cliche not in lowered, f"saturated cat-joke angle: {cliche}"


def main() -> None:
    self_check(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    print(LINE)
    print(f"wrote {out}: {len(LINE)} chars, 1 line")


if __name__ == "__main__":
    main()
