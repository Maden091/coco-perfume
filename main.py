#!/usr/bin/env python3
"""Print a beginner rollerball perfume recipe, built backwards.

The blend is an original, inspired by the public notes of a
well-known citrus-floral fragrance: orange and bergamot over
rose, jasmine and lychee, on patchouli, vetiver, vanilla and
white musk. The twist is the order of work -- base notes go
into the bottle first and the fragile citrus last, so the
bright opening is still there after the resting week.

The recipe text is stored as a tuple of display lines and
joined at print time, which keeps every line short in source
and makes the exact output easy to eyeball.
"""

LINES = (
    "Orange Over a Paris Coat — a 10 ml rollerball, built backwards",
    "",
    "You need: a 10 ml glass rollerball bottle, a small funnel or",
    "pipette, perfumer's alcohol (or high-proof vodka), and these",
    "fragrance/essential oils: patchouli, vetiver, vanilla, white",
    "musk, rose, jasmine, lychee, bergamot, sweet orange.",
    "",
    "1. Base first (the coat): into the empty bottle add 6 drops",
    "   patchouli, 3 drops vetiver, 5 drops vanilla, 6 drops white",
    "   musk. Roll the bottle between your palms for ten seconds.",
    "2. Heart (the lining): add 8 drops rose, 5 drops jasmine,",
    "   4 drops lychee. This is the soft, slightly fruity floral",
    "   middle — if lychee oil is hard to find, use 2 extra drops",
    "   of rose and a drop of vanilla instead.",
    "3. Top last (the scarf): add 10 drops bergamot and 8 drops",
    "   sweet orange. Citrus fades first in the bottle, so it goes",
    "   in last and gets the biggest share.",
    "4. Fill the rest of the bottle with perfumer's alcohol, cap",
    "   it, and shake gently. Label it with today's date.",
    "5. Rest it in a dark cupboard for 7 days, shaking once a day.",
    "   It smells sharp on day one and like itself by day seven.",
    "6. To wear: one roll on each wrist and one behind each ear.",
    "   Do not rub your wrists together; let it dry on its own.",
    "",
    "Tune it once, after the rest: too earthy, add 4 drops orange;",
    "too sweet, add 2 drops vetiver; gone in an hour, add 3 drops",
    "white musk and rest it three more days. Patch-test on your",
    "inner elbow first, and keep it off broken skin and out of",
    "sunlight on skin — bergamot can make skin sun-sensitive, so",
    "prefer bergapten-free (FCF) bergamot oil if you can get it.",
    "An original inspired-by blend, not the commercial formula.",
)

# Every public note the recipe promises to use; the guard below
# refuses to print a version that quietly drops one of them.
REQUIRED_NOTES = (
    "sweet orange",
    "bergamot",
    "rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)

MAX_CHARS = 2400


def recipe_text() -> str:
    """Assemble the printable recipe from its display lines."""
    return "\n".join(LINES)


def check_recipe(text: str) -> str:
    """Guard: every promised note named, recipe still compact."""
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"recipe is missing notes: {', '.join(missing)}")
    if len(text) > MAX_CHARS:
        raise ValueError("recipe has grown past its size budget")
    return text


def run() -> int:
    print(check_recipe(recipe_text()))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
