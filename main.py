#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes an upgraded one-pack instant noodle recipe (broth boost,
protein, veg, cook steps, build, two variations, three anti-soggy
tips) to /output/entry.txt. Python 3 standard library only,
deterministic, no network access.
"""

import os
import sys

ENTRY = 'UPGRADED ONE-PACK RAMEN\nBroth boost: 500 ml water, seasoning sachet, 1 tbsp soy sauce, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp peanut butter, 1 crushed garlic clove. Simmer 2 min.\nProtein: 1 egg, soft-boiled 6.5 min, peeled; 60 g sliced sausage or chicken, seared 1 min a side.\nVeg: 1 spring onion, sliced; 30 g spinach; 4 mushrooms, sliced.\nCook: bring broth to a rolling boil, add noodles, cook 2 min 30 sec only, stirring. Kill the heat, stir in spinach and mushrooms — residual heat wilts them.\nBuild: noodles first, ladle broth, lay egg halves cut-side up, add protein, onion, lime and extra chilli crisp. Eat now.\nVariations: (1) Creamy tom yum: swap peanut butter for 2 tbsp coconut milk plus lime juice. (2) Breakfast bowl: fried egg sunny-side up, crispy bacon, a dash of hot sauce.\nAnti-soggy: (1) Undercook noodles by 30 sec — they keep cooking in hot broth. (2) Never boil veg with the noodles; add off-heat. (3) Eat within 5 min; reheat broth only, never the noodles.'

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(entry: str) -> None:
    """Pre-write gate checks: non-blank UTF-8 text, 1-1000 characters."""
    if not isinstance(entry, str):
        sys.exit("error: entry is not a string")
    if not entry or not entry.strip():
        sys.exit("error: entry is empty or only whitespace")
    if len(entry) < MIN_CHARS or len(entry) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(entry)} chars, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    # The file must decode as UTF-8; reject anything that cannot round-trip.
    entry.encode("utf-8")


def verify() -> None:
    """Read-back verification: the file must contain exactly the entry
    plus one trailing newline, nothing more. Any mismatch is fatal."""
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        sys.exit(f"error: cannot read back {OUTPUT_PATH}: {exc}")
    expected = ENTRY + "\n"
    if content != expected:
        sys.exit(
            "error: read-back mismatch: "
            f"expected {expected!r}, got {content!r}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    verify()
    print(f"wrote and verified {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
