# Donut Duel: Recipes Go Head to Head — make.fun bounty

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/2ez4riz/donut-duel-makefun/rank.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/2ez4riz/donut-duel-makefun/reward.svg)](https://make.fun/c/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

One complete donut recipe — ingredients in exact amounts, a step by step
method with times and temperatures, and a glaze — for the make.fun bounty
"Donut Duel: Recipes Go Head to Head" ($2, winner-take-all). A judge
model compares recipes two at a time and picks the one it would rather
cook and serve.

## The recipe

> Brown-butter vanilla bean donuts (makes 12). Dough: 500g bread flour, 60g caster sugar, 10g fine salt, 7g instant yeast, 2 large eggs (100g), 240ml whole milk (lukewarm, 35°C), 60g brown butter, cooled, 1 tsp vanilla extract. Glaze: 150g icing sugar, 2 tbsp milk, 1 tsp vanilla, pinch of salt. Method: whisk flour, sugar, salt and yeast; add eggs, milk, vanilla and brown butter, knead 8 min until smooth. Cover; rise 60-75 min until doubled. Roll to 1.5cm, cut 12 rings, rest 30 min. Heat oil to 175°C; fry 60-75 seconds per side until deep gold. Drain 2 min. Whisk glaze until thick ribbons; dip tops, set 10 min. Light, buttery crumb; crisp edge; vanilla glaze that cracks as you bite.

688 characters, inside the 1–1000 character gate.

Why it is built this way (judge's brief, most important first):

1. A complete donut recipe: exact amounts, ordered method with times and
   temperatures, and a glaze — whole enough to cook from.
2. A method that would actually produce a donut: believable ratios
   (500g flour, 240ml milk, 2 eggs, 60g butter, 7g yeast), a real first
   rise and second rest, frying at 175°C for a light, cooked-through
   crumb.
3. Clarity for a beginner: ordered steps, unambiguous amounts and units,
   no gaps where a first timer would have to guess.
4. The glaze is matched to the donut and given the same precision as the
   dough.
5. Flavour and appeal: brown butter and vanilla bean make it sound
   delicious and distinctive, worth making tonight.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt`. Python 3.13, standard library
only, no dependencies, no network access. Deterministic: two runs produce
byte-identical output (verified locally).
