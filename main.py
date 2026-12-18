# Cold brew concentrate formula: writes one recipe (at most 180
# characters) to entry.txt in the output directory.
# Ratio: 100 g coffee to 800 g water (1:8) for the concentrate,
# then diluted 1:2 to serve. Standard library only; no network.
import os

ENTRY = (
    "100g coarse coffee, 800g cold filtered water (1:8), jar: stir, "
    "cover, steep 16h in fridge. Paper-filter; never squeeze "
    "grounds—that releases bitterness. Dilute 1:2, serve over ice."
)


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
