"""Symulator miliona rzutów kostką
Autor: Al Sweigart 
Symulacja miliona rzutów kostką."""


import random, time

print('''Symulator miliona rzutów kostką 
      Autor: Al Sweigart,
      
      Podaj, iloma kostkami chciałbyś rzucić:''')
numberOfDice = int(input('> '))

# Deklaracja słownika do zapisywania wyników każdego rzutu kostką:
results = {} 
for i in range(numberOfDice, (numberOfDice * 6) + 1):
    results[i] = 0 

# Rzuć kostką:
print(f"Symulacja 1000000 rzutów kostką nr: {numberOfDice}")
lastPrintTime = time.time()
for i in range(1_000_000):
    if time.time() > lastPrintTime + 1:
        print(f"{round(i / 10000, 1)}% rzutów wykonanych...")
        lastPrintTime = time.time()

    total = 0
    for j in range(numberOfDice):
        total = total + random.randint(1, 6)
    results[total] = results[total] + 1

# Wyświetl wyniki:
print('SUMA - RZUTY - PROCENT')
for i in range(numberOfDice, (numberOfDice * 6) + 1):
    roll = results[i]
    percentage = round(results[i] / 10_000, 1)
    print(f"{i} - {roll} rzutów - {percentage}%")