# Generar lista de 10 números aleatorios (for) #
import random

numeros = []

for i in range(10):
    numeros.append(random.randint(1, 100))

print("Lista de números aleatorios:", numeros)
