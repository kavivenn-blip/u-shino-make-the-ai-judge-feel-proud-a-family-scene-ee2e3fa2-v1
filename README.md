# Make the AI Judge Feel Proud: A Family Scene — V1

A program that writes one short family scene (one line, under 280
characters) to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

The program is deterministic: it writes the same fixed text on every run,
with no network access and no dependencies beyond the Python standard
library. It creates `/output` if needed and writes the file with mode
0644.

## The scene

> Mum burns the toast every Sunday and Dad eats the blackest slice first, every time, like it's the best part. Thirty years on, she still makes two extra 'just in case' — and he still pretends it's an accident.
