import random, sys
from difflib import SequenceMatcher
from data import load, save

exam = load("exam.jsonl")
exam += load("exam-2.jsonl")

def in_exam(text):
    for q in exam:
        old = q["order"]
        m = SequenceMatcher(None, text, old)
        if m.ratio() > 0.9:
            return True
    return False

seen, good, near = set(), [], 0
rows = []
for name in sys.argv[1:]:
    rows += load(name)
for r in rows:
    if in_exam(r["order"]):
        near += 1
    elif r["order"] not in seen:
        seen.add(r["order"])
        good.append(r)

random.seed(7)
random.shuffle(good)
n = len(good) // 10
save("checking.jsonl", good[:n])
save("practice.jsonl", good[n:])
print("Too near the exam:", near)
double = len(rows) - near - len(good)
print("Doubles:", double)
print("Practice:", len(good) - n)
print("Checking:", n)
