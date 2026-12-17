"""Luxury vanilla coffee room scent recipe.

The frozen entry below is a room-scent recipe, not a food recipe:
salt-dough discs carry the baked coffee base, while raw vanilla is
pressed on only after baking so its aroma is not cooked off. The
discs are hung by the door and briefly re-warmed before guests
arrive for a single, deliberate scent burst.

Running this module writes the entry, unchanged, to
``/output/entry.txt``. Keep the discs dry between uses; moisture
would soften the salt dough and mute the scent.
"""

import os

ENTRY = "For Jonas, who forfeits his Airbnb cleaning deposit if guests walk into yesterday's curry: mix 200g flour, 100g fine salt, 20g fine coffee grounds and 90ml water; roll 8mm thick, cut eight 7cm discs, bake at 120C for 2 hours, turning once, until bone-dry. Vanilla never meets the oven: press seeds of 2 pods (about 6g) with 20g vanilla sugar into both warm faces, where heat can free it. Hang by the door; 15 minutes before guests, re-warm at 80C for 10 minutes for one deliberate scent burst. Baked coffee is the biscuit-dark base, raw vanilla blooms over it. Room scent only: not food, never on skin, keep dry."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Write the frozen entry text to the output file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
