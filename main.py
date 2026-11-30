#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output), then reads it
back and verifies it matches the recipe exactly, is 1-1000 characters
long, and is not only whitespace. Exits non-zero on any failure.

Standard library only; no network, no files outside the output dir.

Verified baker's proportions for the 1 kg of high-protein flour:
hydration ~60% (500 ml milk + 2 eggs), yeast 1.1% (11 g),
salt 1.8% (18 g), sugar 12% (120 g), butter 8% (80 g).
"""

import os
import sys

ENTRY = (
    "1 kg high-protein flour, 500 ml warm milk, 2 eggs, 120 g sugar, "
    "11 g instant yeast, 18 g salt, 80 g soft butter, 1 tsp vanilla. "
    "Mix flour and milk; rest 20 minutes. Add sugar, yeast, salt, eggs, "
    "vanilla; knead 10 minutes. Add butter; knead 8 minutes until smooth "
    "and elastic. Cover; rise 60-90 minutes until doubled. Roll 1.5 cm "
    "thick; cut 8 cm rings. Proof 30-45 minutes until puffy. Fry in oil "
    "at 175°C, 60-90 seconds per side, until deep golden. Drain 2 minutes. "
    "Toppings: (1) vanilla glaze - 200 g icing sugar + 3 tbsp milk + "
    "1 tsp vanilla; dip warm donuts. (2) cinnamon sugar - 100 g sugar + "
    "2 tsp cinnamon; toss while warm. Tips: fry at 175°C - cooler oil "
    "makes greasy donuts. Don't over-proof; a pressed dent should spring "
    "back slowly. Cool 5 minutes before glazing so it sets."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()

    if written != ENTRY:
        print("FAIL: entry.txt does not match the recipe exactly", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 1000:
        print(
            f"FAIL: entry length {len(written)} is outside the 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1

    print(f"OK: wrote entry.txt ({len(written)} characters, gate 1-1000)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
