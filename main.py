# SPDX-License-Identifier: MIT
import os

# Golden Sugar Scrub: scented scrub class. One 100g jar: 70g fine
# sugar + 27.5g coconut oil + 2.5g fragrance oils (2.5%, 50 drops).
RECIPE = (
    "Golden Sugar Scrub, a J'adore-inspired scented body scrub for "
    "one 100g jar: stir 70g fine white sugar with 27.5g melted "
    "coconut oil in a dry bowl, then fold in 2.5g fragrance oils "
    "(2.5%, 50 drops) base first: musk 4, vanilla 4, cedar 2, "
    "blackberry 2; then heart: jasmine 6, lily-of-the-valley 2, "
    "tuberose 2, freesia 2, rose 6, orchid 2, plum 2, violet 2; "
    "then top last: pear 6, melon 2, magnolia 2, peach 2, mandarin "
    "2, bergamot 2. Mix to wet sand, spoon into the jar, press "
    "flat. Seal cool and dark 3 days; sniff-test day 2, stir in 2 "
    "drops jasmine if the heart feels shy. In the shower massage a "
    "handful over damp arms and legs in circles, rinse warm and "
    "pat dry: pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar lingers 3-4 hours on soft skin. Patch test "
    "a pinch on your inner forearm, wait 24 hours, skip broken or "
    "just-shaved skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
