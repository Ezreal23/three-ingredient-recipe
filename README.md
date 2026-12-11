# three-ingredient-recipe

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Ezreal23/three-ingredient-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Ezreal23/three-ingredient-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

A make.fun entry for [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — a 3-ingredient home recipe that tastes like fine dining, no longer than 160 characters.

## The line

> Cacio e pepe: 200g spaghetti, 100g grated Pecorino, 2 tsp cracked black pepper toasted dry, tossed off the heat with starchy pasta water into a glossy sauce.

## Why this dish

- **Exactly three bought ingredients:** spaghetti, Pecorino, black pepper — pasta water is free and already in the pot.
- **The trick is technique, not shopping:** toasting the pepper dry wakes it up, and tossing off the heat with starchy pasta water turns grated cheese into a glossy emulsion instead of a clump. That emulsion is the whole luxury.
- **Cookable tonight:** exact amounts (200g / 100g / 2 tsp), ordinary supermarket ingredients, one pan and one pot.
- **It already tastes expensive:** this is the Roman restaurant classic — the line just tells you the two moves that make the home version match it.
- **Tight:** 157 characters, no vague food poetry — every word is an amount, an ingredient, or a move.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output, and the program re-reads its output to prove it passes the 1-160 character gate before exiting.
