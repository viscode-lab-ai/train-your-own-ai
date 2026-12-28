bills = [(1, 40), (2, 80), (3, 120)]
price = 10
step = 0.1

for turn in range(1, 9):
    total = 0
    for kilos, paid in bills:
        guess = price * kilos
        mistake = paid - guess
        price = price + step * mistake
        total = total + abs(mistake)
    print("Round", turn,
          "price", round(price, 1),
          "mistakes", round(total, 1))
