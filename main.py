"""One Pack, One Seriously Upgraded Bowl - entry writer.

Writes the recipe text to /output/entry.txt (UTF-8, no trailing newline).
Python 3.13 standard library only.
"""

import os

ENTRY = """PEANUT-LIME FIRE BOWL (one pack)
Broth: 1 tbsp peanut butter, 1 tsp white miso, 1 tsp chilli crisp, 1 tsp lime juice, 1/2 tsp sugar.
Protein: 80 g firm tofu, cubed, fried 3 min in 1 tsp oil till golden.
Veg: 60 g shredded cabbage, 40 g frozen peas, 2 spring onions sliced.
Egg: 1 egg, boiled 6.5 min, halved.
Top: 1 tsp toasted sesame seeds, extra chilli crisp, lime wedge.
Cook: boil 500 ml water on high; add egg, 6.5 min, lift out and cool. Cook noodles 2 min 30 sec in it on medium-high; drain, keep 120 ml. Off heat, whisk peanut butter, miso, chilli crisp, lime, sugar into the 120 ml, stir in seasoning, noodles, cabbage, peas; toss 1 min on low. Top with tofu, egg, onions, sesame, lime.
Variations: (1) 1 tbsp tahini + 1 tsp honey instead of peanut butter. (2) 80 g sliced sausage, fried 4 min, instead of tofu; vinegar 1 tsp for lime.
Tips: (1) Keep only 120 ml water: broth coats, not drowns, noodles. (2) Lime off heat keeps its brightness. (3) Serve at once: noodles soggy in 5 min."""

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Gate: UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} outside gate 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")


def main():
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, OUTPUT_PATH)
    print(f"wrote {len(data)} bytes / {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
