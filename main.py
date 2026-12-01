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
    "and every gram is real food, not powder. "
    "Bake it at 250 degrees for ten minutes on a stone or steel, "
    "so the crust crisps while the cheese browns. "
    "Slice it thick, pull it apart, and taste the difference a kilo of honest protein makes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
