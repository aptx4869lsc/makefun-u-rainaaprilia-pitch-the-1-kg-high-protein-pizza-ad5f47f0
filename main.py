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
    "with a crisp, blistered crust, a sharp tomato sauce and plenty of cheese to make it worth baking. "
    "A home oven, shop-bought ingredients, one mixing bowl and one baking tray: "
    "a weeknight dinner that eats like a feast."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
