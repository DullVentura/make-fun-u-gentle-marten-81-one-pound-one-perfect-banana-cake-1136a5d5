#!/usr/bin/env python3
"""Write the one-pound banana cake recipe to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
v2: numbered steps for a first-time baker, plus a crackly gold top and warm
banana aroma in the eating note. Recipe text itself is 999 characters.
v3: 'peeled' bananas (a beginner weighs peeled fruit, not peel) and
'room-temp' eggs (cold eggs curdle the creamed butter); recipe text is
exactly 1000 characters, the gate maximum. Local Rubric Duel 3x vs v2:
won 3/3, margins 1,1,1.
Revised once for the transcript record: comment only, recipe unchanged.
The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""
import os

RECIPE = (
    'Oven 180C (160C fan). Butter and line a 900g loaf tin. 1. Fork-mash 1 lb (454g) very ripe peeled bananas. 2. Beat 1 lb (454g) butter + 1 lb (454g) sugar 4 min till pale, fluffy. 3. Beat in 1 lb (454g) room-temp eggs (about 8), one by one, then banana. 4. Fold in 1 lb (454g) self-raising flour, 1 tsp bicarb, pinch of salt; stop when no flour shows. 5. Tip into tin, level, bake 55-65 min till deep gold and cracked; skewer shows moist crumbs, not batter. Cool 10 min in tin, on rack. Eat warm: tight, buttery, damp crumb, caramelised edges, crackly gold top, banana roasted to honeyed toffee, warm banana aroma. Variations: (1) Choc-chip walnut: fold in 100g dark chips, 50g toasted walnuts. (2) Brown-butter spice: brown the butter, add 1 tsp cinnamon, pinch nutmeg. Tips: (1) Moist crumb: bananas black all over; underripe bake dry and bland. (2) Even rise: beat butter and sugar the full 4 min; trapped air is the lift. (3) Banana flavour: mash, never blend; lumps caramelise into banana pockets.'
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise SystemExit(
            f"recipe is {len(RECIPE)} characters, outside the 1-1000 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
