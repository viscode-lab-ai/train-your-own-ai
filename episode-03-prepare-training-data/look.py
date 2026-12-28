import random
from data import load

rows = load("made.jsonl")
for r in random.sample(rows, 30):
    print(r["order"])
    for a in r["answer"]:
        print("   ", *a.values())
