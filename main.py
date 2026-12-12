"""Entry for make.fun competition u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.

Writes one brown-butter donut recipe to /output/entry.txt.
"""
import os

LINE = "Brown-butter glazed donuts: whisk 250g flour, 50g sugar, 7g instant yeast and 1/2 tsp salt; add 120ml warm milk, 1 egg and 40g melted butter, knead 8 minutes, rise 1 hour. Roll 1.5cm thick, cut rings, proof 30 minutes. Fry at 175C, 60-75 seconds per side, drain. Glaze: brown 60g butter, whisk with 150g icing sugar, 2-3 tbsp milk and a pinch of salt; dip warm donuts once, let set 5 minutes. Crisp edges, pillowy middle, toffee glaze."


def write_entry(line, out_dir):
    """Validate the entry text and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > 900:
        raise ValueError("entry text is over the 900-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
