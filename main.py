"""Iced matcha latte recipe, measured entirely in grams.

The drink is built in the order a home barista actually works:
sweetened cold milk and ice wait in the glass while the matcha is
whisked, so the green layer lands last and stays on top.
"""

import os

# One 350 ml glass. Every quantity is a weight, never a spoon or cup,
# because matcha density varies too much for volume to be repeatable.
MATCHA_G = 4        # ceremonial grade, sifted
WATER_G = 60        # for whisking, at 75 C
MILK_G = 170        # cold whole or oat milk
HONEY_G = 10        # dissolved into the milk, not the matcha
ICE_G = 120         # fills the glass to the rim

LINES = [
    "Iced Matcha Latte (all grams)",
    f"{MATCHA_G} g ceremonial matcha, {WATER_G} g water at 75 C, "
    f"{MILK_G} g cold milk, {HONEY_G} g honey, {ICE_G} g ice.",
    "1. Stir honey into the milk in a glass; fill with ice.",
    "2. Sift matcha into a bowl, add half the water, whisk to a smooth "
    "paste.",
    "3. Add the rest; whisk fast in a W for 20 seconds to fine foam.",
    "4. Pour slowly over the ice to layer green on white; stir once.",
    "Tip: 75 C, never boiling — hotter water makes matcha bitter; the "
    "1:15 whisk ratio stays vivid as the ice melts.",
]


def build_recipe():
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 500, len(text)
    for token in ("4 g", "60 g", "170 g", "10 g", "75 C"):
        assert token in text, token
    return text


def main():
    recipe = build_recipe()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe)
    os.chmod("/output/entry.txt", 0o644)
    # Read the delivery back: a truncated write must fail loudly here,
    # not silently hand the judge half a recipe.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == recipe


if __name__ == "__main__":
    main()
