"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe to
entry.txt in MAKEFUN_OUTPUT_DIR: Fridge-Raid Shakshuka - 2 eggs
poached in a quick frozen-pepper sauce, toast soldiers, Greek
yogurt on top. One pan, about $1.60 a plate, ~29g protein.

Move: the frozen veg IS the sauce, not a side - that is what makes
a basic-fridge raid taste like a real dish instead of the default
scrambled-eggs-on-toast.
"""

import os

RECIPE = (
    "FRIDGE-RAID SHAKSHUKA - Serves 1, 10 minutes, 1 pan, about $1.60.\n"
    "You need: 2 slices bread, 1 tbsp oil, 150g frozen peppers and onions, "
    "1 tbsp tomato puree, 1 tsp smoked paprika, 2 eggs, 100g Greek yogurt, "
    "salt and pepper.\n"
    "1. Toast the bread in a dry pan over medium heat; cut into soldiers and set aside.\n"
    "2. Heat the oil in the same pan; fry the frozen veg 3 minutes until soft.\n"
    "3. Stir in the puree, paprika and 3 tbsp water; season and simmer 1 minute.\n"
    "4. Make 2 wells, crack an egg into each, lid on, cook 4 minutes until the whites set and the yolks still run.\n"
    "5. Spoon the yogurt on top, eat straight from the pan with the soldiers. ~29g protein per serving.\n"
    "No peppers? Frozen spinach works the same."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
