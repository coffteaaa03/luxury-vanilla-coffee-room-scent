import os
ENTRY = "For Jonas, who forfeits his Airbnb cleaning deposit if guests walk into yesterday's curry: mix 200g flour, 100g fine salt, 20g fine coffee grounds and 90ml water; roll 8mm thick, cut eight 7cm discs, bake at 120C for 2 hours, turning once, until bone-dry. Vanilla never meets the oven: press seeds of 2 pods (about 6g) with 20g vanilla sugar into both warm faces, where heat can free it. Hang by the door; 15 minutes before guests, re-warm at 80C for 10 minutes for one deliberate scent burst. Baked coffee is the biscuit-dark base, raw vanilla blooms over it. Room scent only: not food, never on skin, keep dry."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
