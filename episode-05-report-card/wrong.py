import sys
from check import read
from data import load

n = 0
for q in load(sys.argv[1]):
    if not q["marks"][2]:
        n += 1
        print(n, q["order"])
        for row in read(q["got"]) or ["?"]:
            print("    ", *row)
