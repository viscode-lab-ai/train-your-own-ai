import json

def load(name):
    with open(name) as f:
        return [json.loads(x) for x in f]

def save(name, rows):
    with open(name, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
