# Tirar dado hasta sacar un 6 (while) #

import random

tiros = 0
numero = 0

while numero != 6:
    numero = random.randint(1, 6)  # número entre 1 y 6
    tiros += 1
    print("Salió:", numero)

print("¡Sacaste un 6 después de", tiros, "tiros!")
