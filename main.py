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
    "a meal you can hold in both hands. "
    "Bake it at 250C for ten minutes, slice it hot, "
    "and taste how a whole kilo can still be light, crisp and worth the oven."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
