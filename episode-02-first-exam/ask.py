from check import read
from model import ask

rules = open("short.txt").read().strip()
order = "Bhaiya 2 kilo aloo bhej do"
text = ask(rules, order)
print(text)
print(read(text))
