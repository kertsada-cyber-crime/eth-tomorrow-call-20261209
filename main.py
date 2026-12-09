"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp, original ETH price call for the next trading day
to /output/entry.txt: one direction, one checkable catalyst, and one exact
invalidation price. No network, no secrets, stdlib only.
"""

import os

ENTRY = (
    "ETH drops toward $1,370 tomorrow as the Federal Reserve's rate "
    "decision lands into extreme fear, with ETH already below every "
    "major moving average. Wrong if ETH trades above $1,467.20."
)


def main() -> None:
    # Gate check: the entry must be 1-240 UTF-8 characters, 1-2 sentences.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.count(". ") == 1 and ENTRY.endswith("."), (
        "entry must be exactly two sentences"
    )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
