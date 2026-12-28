from data import save
from make import *

random.seed(11)
STOP = ["nahi chahiye", "rehne do", "cancel",
        "mat bhejna", "hata do", "mat dena"]
SORRY = ["nahi", "sorry", "arre nahi"]
BEFORE = ["aaj party hai, ", "suno bhaiya, ",
          "main bahar hoon, ", "jaldi hai, ",
          "mummy ne bola, ", "kal chhutti, "]
AFTER = [", taaza dena", ", achhe wale",
         " bachhon ke liye", " ghar pe",
         ", paise kal dunga", ", shaam tak"]

def cancelled():
    parts = some(pick([2, 2, 3]))
    glue = pick([", ", " aur "])
    text = glue.join(p[1] for p in parts)
    gone = pick(parts)
    parts.remove(gone)
    text += f", {gone[2]} {pick(STOP)}"
    return row(text, parts)

def changed():
    old = part()
    new = dict(old[0])
    say, n = pick(NUMBERS[new["unit"]])
    new["quantity"] = n
    unit = pick(UNITS[new["unit"]])
    say = f"{pick(SORRY)} {say} {unit}"
    text = f"{old[1]}, {say}".strip()
    return row(text, [(new,)])

def talking():
    r = order(pick([1, 2]))
    if pick([True, False]):
        r["order"] = pick(BEFORE) + r["order"]
    else:
        r["order"] += pick(AFTER)
    return r

rows = []
for i in range(70):
    rows.append(cancelled())
    rows.append(changed())
    rows.append(talking())
save("more.jsonl", rows)
print(len(rows), "new examples")
