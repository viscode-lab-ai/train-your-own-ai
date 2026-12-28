[← All episodes](../README.md)

# Episode 3: Prepare Your Training Data the Right Way

![Prepare Your Training Data the Right Way](assets/thumbnail.jpg)

**The one idea: good examples matter more than many examples.**

The same small AI, 360 examples each, the same exam with 67 orders:

| Training with | Completely right |
|---|---|
| bad examples (wrong units, mixed forms, only easy ones, the same again) | 6 of 67 |
| good examples | 47 of 67 |

## Files

| File | What it is |
|---|---|
| `by-hand.jsonl` | 20 examples, written by hand |
| `words.py` | Only lists of words. Add your own shop here |
| `not-orders.txt` | 40 messages that are not orders |
| `make.py` | Makes the examples |
| `clean.py` | Removes doubles and exam orders, mixes, and splits |
| `count.py`, `look.py`, `broken.py` | Count the types, read 30, find a broken line |
| `practice.jsonl`, `checking.jsonl` | The result: 360 for practice, 39 for checking |
| `exam.jsonl` | The secret exam. Never train with it |

## Run it

Put all files into your folder `train-your-own-ai`. Then:

```
uv run make.py
uv run count.py made.jsonl
uv run clean.py made.jsonl
uv run look.py
```

## If you got an error

| Message | Fix |
|---|---|
| `JSONDecodeError: Expecting ...` | One line is broken. `uv run broken.py practice.jsonl` prints its number |
| `FileNotFoundError` | The file must be in the same folder. Check the name |

## Your small task

`find-three.jsonl` has six examples, and three mistakes. One has a wrong unit, one has a different form, and one
customer changed their mind. Find them.
