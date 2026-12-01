#!/usr/bin/env python3
"""Brown-Butter Miso Noodles -- make.fun program/v1 entry.

Writes one complete recipe for upgrading a single pack of instant
noodles to entry.txt in the output directory. The twist: the butter
is browned until nutty first, then whisked with miso, peanut butter
and chilli crisp into a paste, so the packet broth turns thick,
savoury and clingy instead of thin and salty. A jammy 6.5-minute
egg, thin pork poached in the broth, and rice vinegar stirred in
off the heat keep the bowl rich, bright and balanced -- and the
noodles are pulled 30 seconds short of packet time so they finish
in the hot broth instead of going soggy.

Deterministic: the same text on every run. Standard library only;
no network, no secrets, no randomness.
"""

import os
import sys

RECIPE = (
    "Brown-Butter Miso Noodles\n"
    "\n"
    "1 pack instant noodles; 15g butter; 1 tbsp miso; 1 tbsp peanut "
    "butter; 1 tsp chilli crisp; 1 tsp rice vinegar; 80g thin pork; "
    "60g spinach; 50g sweetcorn; 4 spring onions; 1 egg; 1 tsp sesame.\n"
    "\n"
    "1. Egg: boil 6.5 min, ice water, peel, halve.\n"
    "2. Brown butter in a pan, medium heat, 2 min, until nutty. "
    "1 garlic clove in, 30 sec, then miso, peanut butter, chilli "
    "crisp, 30 sec, to a paste.\n"
    "3. Add 500ml water and the seasoning. High heat, boil, noodles "
    "in, 2 min.\n"
    "4. Pork in, spread apart, 1 min. Corn and spinach, 30 sec. "
    "Off heat, stir in vinegar.\n"
    "5. Bowl noodles, ladle broth, top with pork, egg, onions, sesame.\n"
    "\n"
    "Variations: Veggie \u2014 100g firm tofu for the pork, fried 2 min "
    "in the butter first. Tomato fire \u2014 2 tbsp tomato paste and a "
    "pinch of sugar for the miso, no peanut butter.\n"
    "\n"
    "Tips: 500ml water, not the packet's \u2014 less water, richer "
    "broth. Noodles 30 sec short of packet time; they finish in hot "
    "broth, stay springy. Vinegar off heat, so acid stays bright."
)

MAX_CHARS = 1000


def output_path():
    """Resolve where entry.txt goes.

    The grader sets MAKEFUN_OUTPUT_DIR (its /output); otherwise use a
    local /output when present, else ./output next to the program.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    if not RECIPE.strip():
        raise ValueError("recipe is empty")
    if len(RECIPE) > MAX_CHARS:
        raise ValueError("recipe exceeds 1000 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
        if not RECIPE.endswith("\n"):
            f.write("\n")


if __name__ == "__main__":
    main()
