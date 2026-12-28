import sys
from data import load

for name in sys.argv[1:]:
    rows = load(name)
    total = [0, 0, 0]
    for q in rows:
        for i in range(3):
            total[i] += q["marks"][i]
    print(f"{name:14}", *total)
