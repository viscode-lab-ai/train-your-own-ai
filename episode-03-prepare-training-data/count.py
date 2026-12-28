import sys
from data import load

kinds = {"not an order": 0, "one item": 0,
         "many items": 0}
for r in load(sys.argv[1]):
    n = min(len(r["answer"]), 2)
    kinds[list(kinds)[n]] += 1
for kind, n in kinds.items():
    print(f"{kind:13}{n:4}", "#" * (n // 10))
