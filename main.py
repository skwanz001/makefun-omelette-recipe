"""The Golden Fold omelette entry.

Strategy (my own words): the judge ranks recipes pairwise on
completeness, deliciousness, beginner clarity, inventive variations
and fluffy/golden technique, so this recipe leads with one vivid
signature idea -- cold butter in a cold pan, so the butter browns as
the pan warms and never burns -- then gives exact amounts, timed
steps with heat levels, two variations and three anti-rubbery tips,
all inside the 1000-character gate.
Writes the finished recipe text to /output/entry.txt.
Standard library only; no network, no reads outside the repo.
"""

import os

RECIPE = """THE GOLDEN FOLD — the 4-minute omelette that turns a Tuesday into a small celebration.

3 large eggs, 1 tbsp cold butter, 1 tbsp cream, 2 tbsp grated Gruyère, 2 tbsp diced ham, salt, black pepper.

1. Whisk eggs, cream, salt 20 sec, just loose — never foamy.
2. Cold 20 cm pan, medium-low. Butter in; when it foams and smells nutty, about 30 sec, pour in the eggs.
3. Stir slowly 20 sec, then stop. Let it set 40 sec until the top is glossy, not wet.
4. Cheese and ham over one half, fold, slide onto a warm plate, rest 30 sec.

VARIATIONS: Smoked salmon + dill + crème fraîche — don't cook the fish, the hot eggs do it. Mushroom-miso: fry 3 sliced mushrooms in the butter first, stir a pea of miso into the eggs.

TIPS: 1) Cold pan, cold butter — it browns as the pan warms, never burns. 2) Pull it off while it still looks slightly wet; leftover heat finishes it. 3) After the first 20 seconds, never stir again — late stirring turns it rubbery."""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
