# Contar cuántos pares salen en 20 lanzamientos (for) #

import random

pares = 0

for i in range(20):
    num = random.randint(1, 100)
    print("Número:", num)
    if num % 2 == 0:
        pares += 1

print("Cantidad de números pares:", pares)
