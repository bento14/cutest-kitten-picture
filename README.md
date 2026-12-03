# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/bento14/cutest-kitten-picture/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/bento14/cutest-kitten-picture/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the Make.fun competition
`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115` ($2, closes
2026-12-03 21:00 WIB).

## The picture

A tiny cream-and-ginger kitten peeking over the rim of a giant ceramic
teacup, paws gripping the rim, big blue eyes wide with delight, steam
curling beside its ear, warm golden morning light on a knitted blanket.
One kitten, face large in frame, cuteness landing in the first second —
warmth first, then craft, then a fresh little scene instead of a plain
portrait.

## How it runs

`main.py` (Python 3, standard library only, no network, no secrets) copies
the bundled `kitten.png` to `/output/entry.png`, after checking it against
the competition gate: a whole PNG, at most 1 MiB and at most 1024x1024
pixels. The shipped image is 1024x683, 906,006 bytes.

```
python3 main.py
# wrote /output/entry.png (1024x683, 906006 bytes)
# verified /output/entry.png (1024x683, 906006 bytes)
```

## Verification (2026-12-03, local run)

- `python3 main.py` exits 0 and writes `/output/entry.png`.
- Output re-read after the copy: PNG, 1024x683, 906,006 bytes — inside
  the gate (≤1,048,576 bytes, ≤1024x1024).
- The output image was inspected visually: kitten face large in frame,
  both eyes and both paws clearly visible, no text, no artefacts.

## Files

- `main.py` — the entrypoint; validates and copies the image.
- `kitten.png` — the AI-generated kitten picture.
- `LICENSE` — MIT.
