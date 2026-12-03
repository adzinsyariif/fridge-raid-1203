import os

TEXT = """Fridge-Raid Protein Scramble on Toast

Ingredients (1 serving): 3 large eggs; 80g frozen mixed veg; 1 thick slice of bread; 60g plain yogurt; 1 tsp oil; 1 tsp soy sauce; salt, black pepper, pinch of chili flakes.

Steps:
1. Toast the bread.
2. Heat oil on medium-high; fry frozen veg 3 minutes until hot and dry.
3. Beat eggs loosely with a fork and a pinch of salt; pour over veg.
4. Scramble gently 2 minutes until just set and glossy.
5. Pile onto toast, spoon cold yogurt on top, finish with soy sauce, pepper and chili flakes.

Protein: about 26g per serving. Total time: 8 minutes, one pan."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
