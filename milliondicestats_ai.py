import random

print("""Symulator miliona rzutów kostką
Autor: Al Sweigart

Podaj, iloma kostkami chciałbyś rzucić:""")

numberOfDice = int(input("> "))

# lista wyników (szybsza niż słownik)
maxTotal = numberOfDice * 6
results = [0] * (maxTotal + 1)

print(f"Symulacja 1 000 000 rzutów {numberOfDice} kostkami...")

for _ in range(1_000_000):

    # szybkie sumowanie rzutów
    total = sum(random.randint(1, 6) for _ in range(numberOfDice))

    results[total] += 1

print("\nSUMA - RZUTY - PROCENT")

for total in range(numberOfDice, maxTotal + 1):

    rolls = results[total]
    percentage = round(rolls / 10000, 1)

    print(f"{total} - {rolls} rzutów - {percentage}%")