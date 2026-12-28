[← All episodes](../README.md)

# Episode 6: Fix Weak Answers with Better Examples

![Fix Weak Answers with Better Examples](assets/thumbnail.jpg)

**The one idea: do not add more of everything. Add what is missing.**

You need the folder `train-your-own-ai` from the lessons before.

## Run it

```
uv run make.py
uv run more.py
uv run clean.py made.jsonl more.jsonl
uv run train.py runs/second
uv run exam.py short.txt second.jsonl runs/second
uv run exam.py short.txt new-2.jsonl runs/second exam-2.jsonl
```

`exam-2.jsonl` is a second exam with 38 orders. It was written before this training.

## Our results, completely right

| Version | First exam, of 67 | New exam, of 38 |
|---|---|---|
| First training, 360 examples | 47 | 22 |
| The same examples, 6 rounds | 50 | 23 |
| 189 more examples of the same kinds | 50 | 21 |
| **189 examples for the weak points** | **62** | **34** |

When the new examples had a different answer form, only 50 of 67 answers were still readable. Keep one form.

## Your small task

Add ten examples of your own for one weak point to `by-hand.jsonl`. Then run `make.py`, `clean.py` and `train.py` again,
with a new folder, for example `runs/third`.
