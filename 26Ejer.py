# Juego de adivinar número con intentos limitados (while) #
import random

secreto = random.randint(1, 10)  # número aleatorio
intentos = 3

while intentos > 0:
    numero = int(input("Adivina un número entre 1 y 10: "))
    if numero == secreto:
        print("¡Correcto, Erwin adivinó el número!")
        break
    else:
        print("Incorrecto. Te quedan", intentos - 1, "intentos.")
    intentos -= 1
