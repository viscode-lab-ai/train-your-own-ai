import sys
from model import ai, ask

ai.model.load_adapter(sys.argv[1])
rules = open("short.txt").read().strip()
for order in [
        "dedh kilo gajar bhej dena",
        "bhindi 2 kilo aur 1 shampoo",
        "1 kilo dal, 2 poha. poha cancel"]:
    print(order)
    print(ask(rules, order))
