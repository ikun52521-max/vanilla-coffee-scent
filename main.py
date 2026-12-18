import os

ENTRY = """Velvet Espresso Vanilla Room Simmer

You need: 750ml water, 3 tbsp coarse dark coffee grounds, 2 tsp vanilla extract, 1 cinnamon stick, 2 crushed cardamom pods, 3 strips orange peel (pith trimmed), 1 tsp brown sugar, pinch of salt.

1. Toast coffee, cinnamon and cardamom in a dry saucepan over medium heat 60 seconds, until fragrant, not smoking.
2. Add water, peel, sugar and salt. Bring just to a boil, then drop to lowest simmer.
3. Stir in vanilla. Simmer uncovered 30-45 minutes, topping up with hot water so it never boils dry.
4. Turn off heat; leave pan in the room, or strain into a heatproof bowl.

Scent: warm espresso softened by creamy vanilla, lifted by orange oil and toasted spice - a quiet hotel lounge, never bitter or cloying. Room scent only; never apply to skin."""


def main():
    text = ENTRY
    if not (1 <= len(text) <= 800):
        raise ValueError(f"entry length {len(text)} outside 1-800")
    if not text.strip():
        raise ValueError("entry is blank")
    for marker in ("vanilla", "coffee", "750ml", "Room scent only"):
        if marker not in text:
            raise ValueError(f"missing required marker: {marker}")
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
