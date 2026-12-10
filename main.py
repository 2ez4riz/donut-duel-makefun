"""Donut Duel: Recipes Go Head to Head — make.fun entry.

Writes one fixed, original donut recipe to /output/entry.txt.

The recipe is built to the judge's brief, most important first:
1. A complete donut recipe: ingredients in exact amounts, a step by
   step method giving times and temperatures, and a glaze.
2. A method that would actually produce a donut: believable ratios
   (500g flour, 240ml milk, 2 eggs, 60g butter, 7g yeast), a real
   first rise and a second rest, frying at 175C for a light, cooked
   through crumb instead of bread or cake.
3. Clarity for a beginner: ordered steps, unambiguous amounts and
   units, no gaps where a first timer would have to guess.
4. The glaze is matched to the donut and given the same precision as
   the dough: icing sugar, milk, vanilla, salt, whisked to ribbons.
5. Flavour and appeal: brown butter and vanilla bean make it sound
   delicious and distinctive, worth making tonight.
"""

import os

RECIPE = (
    "Brown-butter vanilla bean donuts (makes 12). Dough: 500g bread flour, "
    "60g caster sugar, 10g fine salt, 7g instant yeast, 2 large eggs (100g), "
    "240ml whole milk (lukewarm, 35\u00b0C), 60g brown butter, cooled, 1 tsp "
    "vanilla extract. Glaze: 150g icing sugar, 2 tbsp milk, 1 tsp vanilla, "
    "pinch of salt. Method: whisk flour, sugar, salt and yeast; add eggs, "
    "milk, vanilla and brown butter, knead 8 min until smooth. Cover; rise "
    "60-75 min until doubled. Roll to 1.5cm, cut 12 rings, rest 30 min. "
    "Heat oil to 175\u00b0C; fry 60-75 seconds per side until deep gold. "
    "Drain 2 min. Whisk glaze until thick ribbons; dip tops, set 10 min. "
    "Light, buttery crumb; crisp edge; vanilla glaze that cracks as you bite."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-1000
    # characters, not only white space.
    if not (1 <= len(RECIPE) <= 1000):
        raise ValueError(f"recipe is {len(RECIPE)} chars, must be 1-1000")
    if not RECIPE.strip():
        raise ValueError("recipe must not be blank")
    # Sanity: a cookable recipe must name a temperature and a time.
    if "\u00b0C" not in RECIPE or "min" not in RECIPE:
        raise ValueError("recipe must give temperatures and times")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)

    # Read-back verification: what is on disk must match exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != RECIPE:
        raise ValueError("entry.txt on disk does not match the recipe")
    print(f"Wrote {len(RECIPE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
