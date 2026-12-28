import sys, time
from ollama import chat
from check import marks
from data import load

name = sys.argv[1]
rules = []
if len(sys.argv) > 2:
    with open(sys.argv[2]) as f:
        rules = [{"role": "system",
                  "content": f.read()}]

def ask(order):
    user = {"role": "user", "content": order}
    out = chat(model=name, think=False,
               messages=rules + [user],
               options={"temperature": 0})
    return out.message.content

exam = load("exam-2.jsonl")
ask("hello")
start = time.time()
right = 0
for q in exam:
    text = ask(q["order"])
    right += marks(text, q["answer"])[2]
seconds = (time.time() - start) / len(exam)
print("Model:", name)
print("Completely correct:", right)
print("Seconds for one order:",
      round(seconds, 2))
