import json

def read(text):
    start = text.find("[")
    end = text.rfind("]") + 1
    try:
        rows = json.loads(text[start:end])
        return sorted(
            [r["item"].lower(), r["quantity"],
             r["unit"]] for r in rows)
    except Exception:
        return None

def marks(text, right):
    mine = read(text)
    if mine is None:
        return [0, 0, 0]
    right = read(json.dumps(right))
    items = [r[0] for r in mine]
    names = [r[0] for r in right]
    return [1, items == names, mine == right]
