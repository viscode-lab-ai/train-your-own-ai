from data import load

for r in load("more.jsonl")[:6]:
    print(r["order"])
    print("   ", *[a["item"] for a in r["answer"]])
