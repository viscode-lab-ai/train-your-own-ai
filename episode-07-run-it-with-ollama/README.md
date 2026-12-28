[← All episodes](../README.md)

# Episode 7: Run Your Own Model on Your Computer

![Run Your Own Model on Your Computer](assets/thumbnail.jpg)

**The one idea: after training, your model can work like any other local model.**

You need the folder `train-your-own-ai` with your notes in `runs/second`, and [Ollama](https://ollama.com/download).

## Steps

```
uv run join.py runs/second
git clone --depth 1 https://github.com/ggml-org/llama.cpp
uv pip install sentencepiece ollama
uv run python llama.cpp/convert_hf_to_gguf.py shop-model --outtype q8_0 --outfile shop-small.gguf
ollama create shop -f Modelfile
ollama run shop "3 kilo pyaaz, 1 packet namak"
uv run shop.py
uv run local.py shop
```

No git? Open the [llama.cpp page](https://github.com/ggml-org/llama.cpp), choose **Code > Download ZIP**, and name the folder `llama.cpp`.

For the big version, use `--outtype f16 --outfile shop-big.gguf`, and `ollama create shop-big -f Modelfile-big`.

## Two sizes, the same exam (on our Mac)

| Version | File | Completely right, of 67 | One order |
|---|---|---|---|
| Big, F16 | 994 MB | 62 | 0.28 s |
| Small, Q8 | 531 MB | 62 | 0.25 s |
| Small, with another instruction | 531 MB | 5 | |

Use the same instruction in the `Modelfile` as in the training. Word by word.

## If you got an error

| Message | Fix |
|---|---|
| `No module named 'sentencepiece'` | `uv pip install sentencepiece` |
| `Failed to connect to Ollama` | Open the Ollama app, or run `ollama serve` in a second window |
| `unsupported ... architecture` in `ollama create` | Use the GGUF file, as above, and not the folder |

## Sharing

The original model has the Apache 2.0 licence. If you share your version, keep the licence, and name the original model.

## Your small task

Give your model a new name, and say hello to it. What does it answer, and why?
