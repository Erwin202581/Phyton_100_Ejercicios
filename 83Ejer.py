# Adivinar número secreto con pistas (while) #

import random

secreto = random.randint(1, 50)
intento = 0

while intento != secreto:
    intento = int(input("Adivina el número (1-50): "))
    if intento < secreto:
        print("Más alto ⬆️")
    elif intento > secreto:
        print("Más bajo ⬇️")

print("¡Correcto! El número era", secreto)
