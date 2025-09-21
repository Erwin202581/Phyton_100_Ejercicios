# Juego de adivinar número secreto entre 1 y 50 (while) #

import random
secreto = random.randint(1, 50)
intento = 0

while intento != secreto:
    intento = int(input("Adivina el número (1-50): "))
    if intento < secreto:
        print("Muy bajo")
    elif intento > secreto:
        print("Muy alto")

print("¡Correcto! El número era", secreto)
