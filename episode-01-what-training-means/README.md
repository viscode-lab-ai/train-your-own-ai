[← All episodes](../README.md)

# Episode 1: What Does Training an AI Really Mean?

![What Does Training an AI Really Mean?](assets/thumbnail.jpg)

**The one idea: training means showing an example, checking the answer, correcting a little, and repeating.**

## Setup

Install the free tool [uv](https://docs.astral.sh/uv/getting-started/installation/). Then:

```
mkdir train-your-own-ai
cd train-your-own-ai
uv venv --python 3.12
```

Put `price.py` into this folder. All eight episodes use the same folder.

## Run it

```
uv run price.py
```

The program sees three old bills, and learns the price of one kilo.

| Round | Price | Mistakes together |
|---|---|---|
| 1 | 24.9 | 148.8 |
| 4 | 38.1 | 19.0 |
| 8 | 39.9 | 1.2 |

The right price is 40.

## If you got an error

| Message | Fix |
|---|---|
| `IndentationError: unexpected indent` | All lines inside the round need the same spaces in front |
| The mistakes grow in every round | The step is too big. Go back to `step = 0.1` |

## Your small task

Change the step to `0.01`, and run it again. Look at the price in round 8. What could you change to come near 40?
