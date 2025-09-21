# Simulador de dado 10 veces (for) #

import random
nombre = "Erwin"
print("Tiradas de dado de", nombre, ":")
for i in range(10):
    dado = random.randint(1, 6)  # valores entre 1 y 6
    print("Tirada", i + 1, ":", dado)
print("¡Estas son todas las tiradas del dado,", nombre, "!")