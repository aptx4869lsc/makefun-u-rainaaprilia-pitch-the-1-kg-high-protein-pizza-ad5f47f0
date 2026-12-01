#!/usr/bin/env python3
import os

TEXT = (
    "One kilo of pizza, sixty grams of protein. "
    "Build it on a crust of strong white flour, water, yeast, salt and two beaten eggs, "
    "which is what makes a kilo of dough rich enough to carry the load. "
    "Spread a thin base of passata, then pile on 300 grams of shredded low-moisture mozzarella "
    "and 250 grams of cooked chicken breast, cut small. "
    "Add 150 grams of chopped lean pork, 100 grams of torn turkey, "
    "and a scatter of grated parmesan. "
    "That is roughly 60 grams of protein in one pizza, "
    "a full meal in a single kilo. "
    "Bake it at 250 degrees for ten minutes, "
    "and the crust turns crisp while the cheese browns. "
    "It is worth baking because it proves a pizza can be both a feast and a protein hit, "
    "with shop-bought ingredients and one home oven."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
