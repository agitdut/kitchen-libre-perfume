# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/agitdut/kitchen-libre-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/agitdut/kitchen-libre-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entered in [Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) on make.fun.

A tiny deterministic Python program that writes one short, original
DIY perfume recipe inspired by Libre's public notes: every
ingredient in grams for one 10 g bottle, with top, heart and base
notes, simple mixing and maceration steps, and a patch-test note.
The program validates the 800-character cap and that all ten notes
are present before writing, failing hard if anything is off.

Run it with:

```sh
python3 main.py
```

It writes the recipe to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Standard library
only; two runs produce byte-identical output.
