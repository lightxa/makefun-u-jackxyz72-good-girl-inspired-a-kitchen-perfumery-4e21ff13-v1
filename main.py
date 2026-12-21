"""Entry program for the Good Girl Inspired kitchen perfume bounty."""

import os

ENTRY = """Good Girl Inspired: Kitchen Perfume (30g)
Not the real formula, just a home take on its public notes.
Weigh on a 0.1g scale, fragrance oils only:
Tuberose 1.2g, jasmine sambac 1.0g (bright floral heart)
Coffee 0.6g, cacao 0.6g (dark middle)
Almond 0.8g, tonka bean 0.8g, vanilla 1.0g (sweet base)
Perfumer's alcohol 24.0g
Total 30.0g, about 20% scent oils.
Mix: Put almond, tonka and vanilla in a clean glass bottle. Add coffee and cacao, then tuberose and jasmine. Swirl 1 minute. Pour in alcohol slowly, cap, shake 30 seconds.
Macerate: Label with date. Keep capped in a dark, cool cupboard 14 days, shaking gently once a day for the first week. Cure 7 more days if it smells sharp; 21 days total is sweetest. Decant to a spray bottle.
Use safely: Patch test first: dab a drop inside the elbow, wait 24 hours, and skip it if skin reddens or itches. Never use on broken skin or near eyes. Alcohol is flammable, so mix away from flames, ventilate, and keep from children."""


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
