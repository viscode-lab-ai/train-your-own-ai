import random
from data import load, save
from words import *

random.seed(7)
pick = random.choice

def part():
    item, names, units = pick(ITEMS)
    unit = pick(units)
    say, n = pick(NUMBERS[unit])
    name = pick(UNITS[unit])
    word = pick(names)
    text = pick([f"{say} {name} {word}",
                 f"{word} {say} {name}"])
    text = " ".join(text.split())
    return {"item": item, "quantity": n,
            "unit": unit}, text, word

def some(count):
    parts = {}
    while len(parts) < count:
        p = part()
        parts[p[0]["item"]] = p
    return list(parts.values())

def row(text, parts):
    return {"order": pick(START) + text,
            "answer": [p[0] for p in parts]}

def order(count):
    parts = some(count)
    glue = pick([", ", " aur "])
    text = glue.join(p[1] for p in parts)
    return row(text + pick(END), parts)

if __name__ == "__main__":
    rows = load("by-hand.jsonl")
    for i in range(340):
        rows.append(order(pick([1, 1, 2, 3])))
    for line in open("not-orders.txt"):
        rows.append({"order": line.strip(),
                     "answer": []})
    save("made.jsonl", rows)
    print(len(rows), "examples")
