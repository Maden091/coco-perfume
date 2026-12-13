#!/usr/bin/env python3
"""A beginner DIY perfume in the spirit of Coco Mademoiselle.

Original inspired-by blend from the public notes only: Sicilian
orange and bergamot on top, May rose, jasmine and lychee in the
heart, patchouli, vetiver, vanilla and white musk at the base.
The own idea: build it backwards in a rollerball, base first,
and add the citrus last so the bright opening survives the rest.
"""

RECIPE = """\
Orange Over a Paris Coat — a 10 ml rollerball, built backwards

You need: a 10 ml glass rollerball bottle, a small funnel or
pipette, perfumer's alcohol (or high-proof vodka), and these
fragrance/essential oils: patchouli, vetiver, vanilla, white
musk, rose, jasmine, lychee, bergamot, sweet orange.

1. Base first (the coat): into the empty bottle add 6 drops
   patchouli, 3 drops vetiver, 5 drops vanilla, 6 drops white
   musk. Roll the bottle between your palms for ten seconds.
2. Heart (the lining): add 8 drops rose, 5 drops jasmine,
   4 drops lychee. This is the soft, slightly fruity floral
   middle — if lychee oil is hard to find, use 2 extra drops
   of rose and a drop of vanilla instead.
3. Top last (the scarf): add 10 drops bergamot and 8 drops
   sweet orange. Citrus fades first in the bottle, so it goes
   in last and gets the biggest share.
4. Fill the rest of the bottle with perfumer's alcohol, cap
   it, and shake gently. Label it with today's date.
5. Rest it in a dark cupboard for 7 days, shaking once a day.
   It smells sharp on day one and like itself by day seven.
6. To wear: one roll on each wrist and one behind each ear.
   Do not rub your wrists together; let it dry on its own.

Tune it once, after the rest: too earthy, add 4 drops orange;
too sweet, add 2 drops vetiver; gone in an hour, add 3 drops
white musk and rest it three more days. Patch-test on your
inner elbow first, and keep it off broken skin and out of
sunlight on skin — bergamot can make skin sun-sensitive, so
prefer bergapten-free (FCF) bergamot oil if you can get it.
An original inspired-by blend, not the commercial formula."""


def enforce_brief(candidate: str) -> str:
    """The recipe must name every public note and stay short."""
    notes = (
        "orange", "bergamot", "rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "white musk",
    )
    lowered = candidate.lower()
    missing = [note for note in notes if note not in lowered]
    if missing:
        raise ValueError(f"recipe is missing notes: {missing}")
    if len(candidate) > 2400:
        raise ValueError("recipe is no longer short and simple")
    return candidate


def main() -> None:
    print(enforce_brief(RECIPE))


if __name__ == "__main__":
    main()
