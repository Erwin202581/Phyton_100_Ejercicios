# Tirar moneda 10 veces (for) #

import random

for i in range(10):
    resultado = random.choice(["Cara", "Sello"])
    print("Lanzamiento", i+1, ":", resultado)
