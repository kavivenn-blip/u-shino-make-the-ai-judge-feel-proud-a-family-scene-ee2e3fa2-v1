"""Write one short family scene to /output/entry.txt.

Deterministic, no network, no dependencies beyond the standard library.
The text is embedded here; running this program twice produces
byte-identical output.
"""

import os

TEXT = (
    "Mum burns the toast every Sunday and Dad eats the blackest slice "
    "first, every time, like it's the best part. Thirty years on, she "
    "still makes two extra 'just in case' \u2014 and he still pretends "
    "it's an accident."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
