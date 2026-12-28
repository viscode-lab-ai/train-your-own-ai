[← All episodes](../README.md)

# Episode 2: Give a Small AI Its First Exam

![Give a Small AI Its First Exam](assets/thumbnail.jpg)

**The one idea: we cannot know that training helped, if we did not test before.**

## Setup

You need the folder `train-your-own-ai` from [Episode 1](../episode-01-what-training-means). Then:

```
cd train-your-own-ai
uv pip install torch transformers accelerate
```

Put all files from this folder into it. The first run downloads the model (about 1 GB):
[Qwen2.5 0.5B Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct), Apache 2.0 licence. No account is needed.

## Run it

| Command | What it does |
|---|---|
| `uv run ask.py` | Asks one order, and shows what Python understands |
| `uv run exam.py short.txt short.jsonl` | The exam with a short instruction |
| `uv run exam.py good.txt good.jsonl` | The exam with a very good instruction |

## Our result, before any training

| 67 orders | Correct form | Correct items | Completely right |
|---|---|---|---|
| Short instruction | 64 | 2 | 1 |
| Very good instruction | 67 | 22 | **14** |

So 14 is the number that training must beat. Your numbers can be a little different.

`exam.jsonl` is the secret exam. Never use it for training.

## If you got an error

| Message | Fix |
|---|---|
| `No virtual environment found` | Go into the folder `train-your-own-ai`. Make it with `uv venv --python 3.12` |
| `JSONDecodeError: Expecting value` | The model wrote extra marks. Use the new `read` in `check.py` |
| `No such file or directory` | Check the name of the file, letter by letter |

## Your small task

Write five new orders in your own language, with the right answers. One of them should not be an order.
