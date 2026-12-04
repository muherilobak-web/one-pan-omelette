#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - entry program.

Writes a single complete omelette recipe as plain text to the output
path given as the first argument (default: /output/entry.txt).
Deterministic: no network, no randomness, no clock, no reads outside
this file. The recipe text is a fixed constant below.
"""

import sys
from pathlib import Path

RECIPE = """Golden Lemon-Herb Omelette
Lemon, ricotta, herbs.

Ingredients
3 eggs, 1 tbsp water, 1/4 tsp salt, 1/8 tsp pepper, 1 tbsp butter, 2 tbsp ricotta, 1 tbsp Parmesan, 1 tsp lemon zest, 1 tbsp chives, 1 tbsp parsley, 1 tsp dill.

Steps
1. Beat eggs, water, salt, pepper 30 seconds off heat.
2. Melt butter in an 8-inch pan 1 minute, medium-low, until foam fades, butter glistens.
3. Pour in eggs, stir 30 seconds, medium-low; rest 60 seconds until edges set.
4. Scatter ricotta, salty Parmesan, lemon zest, chives, parsley and dill; cook 30 seconds, low heat, until glossy.
5. Fold in thirds: left to center, right over it; plate, rest 30 seconds off heat.

Variations
- Swap ricotta for 2 tbsp cream cheese, chives for 1 tbsp basil.
- Add 2 tbsp sun-dried tomatoes for tang.

Tips
- Fluffy: water steams the eggs; gentle stirring keeps soft curds.
- Golden: medium-low heat keeps it gold.
- Not rubbery: fold while glossy; residual heat does the rest."""


def main(argv):
    output = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
