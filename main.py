"""Deterministic one-line entry writer (standard library only, no network, no randomness).

Output: entry.txt, at most 1000 chars.
"""
import os


ENTRY = '1kg High-Protein Donuts\nFlour 1kg, yeast 14g, sugar 120g, eggs 4, milk 480ml, butter 90g, salt 12g.\nMix, knead 10 min until smooth. Proof 60 min at 28C until doubled. Roll 1.5cm thick, cut, proof 30 min. Fry at 175C, 90 sec per side, until golden. Drain on a rack.\nGlaze 1: 200g icing sugar + 60ml milk + vanilla. Glaze 2: 150g dark chocolate + 40g butter, melted.\nTips: 1) Cold dough fries less greasy. 2) Do not crowd the oil or the temperature drops. 3) Glaze while warm so it sticks and stays soft.'


MAX_CHARS = 1000


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written or not written.strip() or len(written) > MAX_CHARS or written != ENTRY:
        raise SystemExit("entry.txt failed read-back check")


if __name__ == "__main__":
    main()
