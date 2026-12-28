import csv

with open("prices.csv") as f:
    PRICES = {(r["item"], r["unit"]):
              float(r["price"])
              for r in csv.DictReader(f)}
SAME = {"kilo": "kg", "kilogram": "kg",
        "gram": "g", "pkt": "packet"}

def line(item, quantity, unit):
    unit = SAME.get(unit, unit)
    if unit == "g":
        quantity = quantity / 1000
        unit = "kg"
    price = PRICES.get((item, unit))
    if price is None:
        return 0, "No price. Please ask."
    if not 0 < quantity <= 20:
        return 0, "Is this number right?"
    return price * quantity, ""
