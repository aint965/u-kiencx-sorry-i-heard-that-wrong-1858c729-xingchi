"""Entry for make.fun competition "Sorry, I Heard That Wrong".

Writes a single line -- the apology a smart speaker gives its owner
after mishearing them -- to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Sorry \u2014 I heard 'good night' as 'good knight,' "
    "so I've knighted the cat. He now expects tribute. Ceremony complete."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
