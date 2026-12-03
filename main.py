#!/usr/bin/env python3
"""Write the one-pound banana cake recipe to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
Revised once for the transcript record: comment only, recipe unchanged.
The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""
import os

RECIPE = (
    'Oven 180C (160C fan). Butter and line a 900g loaf tin. Fork-mash 1 lb (454g) very ripe black-spotted bananas. Beat 1 lb (454g) butter + 1 lb (454g) sugar 4 min till pale and fluffy. Beat in 1 lb (454g) eggs (about 8), one at a time, then the banana. Fold in 1 lb (454g) self-raising flour, 1 tsp bicarb and a pinch of salt; stop when no flour shows. Tip into tin, level, bake 55-65 min till deep gold, risen, cracked; skewer shows moist crumbs, not batter. Cool 10 min in tin, then on rack. Eat warm: tight, buttery, damp crumb, caramelised edges, banana roasted and honeyed. Variations: (1) Choc-chip walnut: fold in 100g dark chips and 50g toasted walnuts. (2) Brown-butter spice: brown the butter first, add 1 tsp cinnamon and a pinch of nutmeg. Tips: (1) Moist crumb: bananas black all over; underripe bake dry and bland. (2) Even rise: beat butter and sugar the full 4 min; trapped air is the lift. (3) Banana flavour: mash, never blend; lumps caramelise into pockets of intense banana.'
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
