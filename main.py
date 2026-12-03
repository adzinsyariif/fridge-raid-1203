import os

TEXT = """Fridge-Raid Protein Scramble on Toast

Ingredients (1 serving): 3 eggs; 80g frozen mixed veg; 1 slice bread; 60g plain yogurt; 1 tsp oil; 1 tsp soy sauce; salt and black pepper.

Steps:
1. Toast the bread and set aside.
2. Heat oil in a pan on medium-high; fry the frozen veg 3 minutes until hot and dry.
3. Beat the eggs with a pinch of salt; pour over the veg.
4. Scramble gently 2 minutes until just set but still soft.
5. Pile onto the toast, dollop the yogurt on top, finish with soy sauce and pepper.

Protein: about 26g per serving. Total time: 8 minutes, one pan."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
