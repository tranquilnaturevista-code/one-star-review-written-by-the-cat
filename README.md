# One-Star Review, Written by the Cat

[![One-Star Review, Written by the Cat](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![Rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/tranquilnaturevista-code/one-star-review-written-by-the-cat/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![Reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/tranquilnaturevista-code/one-star-review-written-by-the-cat/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the [make.fun bounty "One-Star Review, Written by the Cat"](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91) ($2 prize, free to enter).

## What it does

`main.py` writes one original one-star review, in the voice of a house cat, of its owner's work-from-home setup to `/output/entry.txt`:

> One star. He bought a $400 chair and gave me the box. I napped on his keyboard all day. The box? Five stars.

The joke is built on one comic idea instead of a list of complaints: the owner splurges on a $400 chair for himself and hands the cat the empty box — the classic feline preference. The cat's revenge is a keyboard nap, the most cat thing possible during a workday, and the punchline flips the review itself: the setup gets one star, but the box gets five. Concrete home-office detail (the chair, the box, the keyboard) keeps the grievance lived-in, and the closing line lands the joke.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same review on every run. The output is 108 characters of UTF-8 text (108 bytes, plain ASCII), 23 words, within the 1–130 character gate, on a single line. Before writing, the program validates the line against the gate (1–130 characters, single line, plain ASCII) and reads the file back afterwards to verify what landed on disk matches exactly.

## Checks

Check the gate by hand before submitting, without writing anything:

```sh
python3 -c "import main; print(main.gate_problems(main.ENTRY) or 'gate ok')"
python3 -c "import main; print(main.entry_stats(main.ENTRY))"
```

A run writes the file and then reports its size in characters and words, for example `wrote 108 characters (23 words) to /output/entry.txt`. When the line breaks the gate the program prints the reason, exits non-zero, and leaves no file behind.
