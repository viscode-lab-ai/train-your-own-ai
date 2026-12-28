import json, sys

lines = open(sys.argv[1])
for n, line in enumerate(lines, 1):
    try:
        json.loads(line)
    except ValueError:
        print("Broken line:", n)
