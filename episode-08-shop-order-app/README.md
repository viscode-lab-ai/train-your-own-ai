[← All episodes](../README.md)

# Episode 8: Final Project: A Shop Order App

![Final Project: A Shop Order App](assets/thumbnail.jpg)

**The one idea: a useful app is the model, plus checks in normal code, plus a person who confirms.**

You need the model `shop` in Ollama from [Episode 7](../episode-07-run-it-with-ollama).

## Run it

Put all files, and the folder `.streamlit`, into `train-your-own-ai`. Then:

```
uv pip install streamlit
uv run streamlit run app.py
```

The app opens only on your own computer (`localhost`). The prices in `prices.csv` are examples. Write your own.

## Who does what

| Part | Job |
|---|---|
| The model | Reads the message |
| Python (`bill.py`) | Finds the price, checks the quantity, calculates the total |
| A person | Looks at the list, repairs it, and says yes |

An honest example: for `1 kilo badam` (almonds, not in our shop), the model writes brinjal, and the app shows no warning.
Only a person can see such a mistake.

## The final comparison: 38 new orders, on our Mac

| Model | Completely right | One order | File |
|---|---|---|---|
| Small model, very good instruction | 5 | 0.23 s | 0.5 GB |
| **Small model, our training** | **34** | 0.2 s | 0.5 GB |
| Qwen3.5 4B, very good instruction | 23 | 0.73 s | 4.0 GB |

The comparison runs with `uv run final.py NAME` or `uv run final.py NAME good.txt`. In the video, `small-old` is the original small
model, brought into Ollama in the same way as in Episode 7, but without our notes. `qwen3.5:4b` comes from `ollama pull qwen3.5:4b`.

The bigger model can do many other jobs, and needs no training. Ours can do only this one.

## Your last task

Use the same steps for another job: sort complaints, or write titles in your own style. First the exam, then the examples,
and only then the training.
