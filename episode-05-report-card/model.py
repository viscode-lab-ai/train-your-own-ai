from transformers import pipeline

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
ai = pipeline("text-generation", NAME,
              dtype="float32",
              device_map="auto")

def ask(rules, order):
    chat = [
        {"role": "system", "content": rules},
        {"role": "user", "content": order}]
    out = ai(chat, do_sample=False,
             max_new_tokens=200)
    talk = out[0]["generated_text"]
    return talk[-1]["content"]
