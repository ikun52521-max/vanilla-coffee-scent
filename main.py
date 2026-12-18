import os

ENTRY = """Velvet Espresso Vanilla Room Simmer

You need: 750ml water, 3 tbsp dark coffee grounds, 2 tsp vanilla extract, 1 cinnamon stick, 2 crushed cardamom pods, 3 strips orange peel (no pith), 1 tsp brown sugar, pinch of salt.

1. Toast coffee, cinnamon and cardamom in a dry pan over medium heat 60 seconds, until fragrant, not smoking.
2. Add water, peel, sugar and salt; bring just to a boil, then lower to gentlest simmer.
3. Stir in vanilla last. Simmer uncovered 30-45 minutes, topping up with hot water; never boil dry or leave unattended.
4. Turn off heat; leave the pan in the room, or strain into a heatproof bowl.

Scent: warm espresso softened by creamy vanilla, lifted by orange oil and toasted spice — a hotel lounge, never bitter or cloying. Room scent only; never apply to skin."""


def main():
    text = ENTRY
    if not (1 <= len(text) <= 800):
        raise ValueError(f"entry length {len(text)} outside 1-800")
    if not text.strip():
        raise ValueError("entry is blank")
    for marker in ("vanilla", "coffee", "750ml", "Room scent only"):
        if marker not in text:
            raise ValueError(f"missing required marker: {marker}")
    # Exact quantities for every ingredient, so the recipe is reproducible.
    for quantity in (
        "750ml water",
        "3 tbsp dark coffee grounds",
        "2 tsp vanilla extract",
        "1 cinnamon stick",
        "2 crushed cardamom pods",
        "3 strips orange peel",
        "1 tsp brown sugar",
        "pinch of salt",
    ):
        if quantity not in text:
            raise ValueError(f"missing exact quantity: {quantity}")
    # Numbered steps must appear once each, in order, before the scent note.
    positions = [text.find(f"\n{n}. ") for n in (1, 2, 3, 4)]
    if any(p < 0 for p in positions) or positions != sorted(positions):
        raise ValueError("steps 1-4 missing or out of order")
    if "\nScent: " not in text or text.index("\nScent: ") < positions[-1]:
        raise ValueError("scent description missing or misplaced")
    # Room scent only: no flammable solvents and no skin application.
    lowered = text.lower()
    for forbidden in ("vodka", "ethanol", "isopropyl", "rubbing alcohol",
                      "everclear", "apply to your skin", "on skin"):
        if forbidden in lowered:
            raise ValueError(f"forbidden term present: {forbidden}")
    if "never apply to skin" not in lowered:
        raise ValueError("missing skin-safety warning")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[{len(text)} characters -> {path}]")


if __name__ == "__main__":
    main()
