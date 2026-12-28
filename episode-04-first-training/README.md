[← All episodes](../README.md)

# Episode 4: Train Your Model for the First Time

![Train Your Model for the First Time](assets/thumbnail.jpg)

**The one idea: LoRA teaches a new habit with a small extra part, and the big model stays the same.**

## On your own computer

You need the folder `train-your-own-ai` from the lessons before, with `practice.jsonl` and `checking.jsonl`.

```
uv pip install trl peft
uv run train.py runs/first
uv run first.py runs/first
```

On our Mac with an Apple chip, the training took about three minutes. A computer without a graphics chip needs much longer.
The folder `runs/first` then has your small notes (about 35 MB). Keep it for the next lessons.

## In Google Colab

1. Open [train.ipynb in Colab](https://colab.research.google.com/github/viscode-lab-ai/train-your-own-ai/blob/main/episode-04-first-training/train.ipynb).
2. Choose **Runtime > Change runtime type > T4 GPU**.
3. Run the cells, one after another. The last cell downloads your notes as `first.zip`.

The free time in Colab is limited, and the limits can change. We ran this notebook in Colab with a free T4.

## The three settings

| Word | In the code | Our value |
|---|---|---|
| round, or epoch | `num_train_epochs` | 3 |
| step size | `learning_rate` | 0.0002 |
| batch | `per_device_train_batch_size` | 8 |

## If you got an error

| Message | Fix |
|---|---|
| `out of memory` | Make the batch smaller: 4, or 2 |
| `No module named 'trl'` | Install the two tools again in this folder |

## Your small task

Train again with only one round into the folder `runs/one`, and compare the answers with `first.py`.
