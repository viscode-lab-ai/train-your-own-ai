[← All episodes](../README.md)

# Episode 5: Read the Report Card

![Read the Report Card](assets/thumbnail.jpg)

**The one idea: a lower training mistake does not always mean a better model.**

You need the folder `train-your-own-ai` from the lessons before, with your trained notes in `runs/first`.

## Run it

| Command | What it does |
|---|---|
| `uv run exam.py short.txt first.jsonl runs/first` | The exam for the trained model |
| `uv run compare.py short.jsonl good.jsonl first.jsonl` | Old and new scores, side by side |
| `uv run wrong.py first.jsonl` | Every wrong answer |
| `uv run normal.py runs/first` | Three normal questions, nothing about a shop |

## Our report card

| 67 orders | Correct form | Correct items | Completely right |
|---|---|---|---|
| Short instruction | 64 | 2 | 1 |
| Very good instruction | 67 | 22 | 14 |
| After the first training | 67 | 55 | **47** |

## Learned by heart

We trained one model on purpose for 40 rounds with only 20 examples. It gets 20 of its own 20 examples right,
but only 21 of 67 in the exam. This is called overfitting.

## A real mistake

The score is terrible? Look at the first line of `exam.py`. If it says `Notes: none, the old model`, you forgot the
folder of your notes.

## Your small task

Write three orders that you think will fail. Put them into `first.py` from Episode 4, and test them.
