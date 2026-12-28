import sys, time
from check import marks
from data import load
from shop import ask

name = sys.argv[1]
exam = load("exam.jsonl")
ask("hello", name)
start = time.time()
right = 0
for q in exam:
    text = ask(q["order"], name)
    right += marks(text, q["answer"])[2]
seconds = (time.time() - start) / len(exam)
print("Model:", name)
print("Completely correct:", right)
print("Seconds for one order:",
      round(seconds, 2))
