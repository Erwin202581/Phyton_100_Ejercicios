#Simulador de moneda hasta que salga “cara” (while) #
import random

moneda = ""
intentos = 0

while moneda != "cara":
    moneda = random.choice(["cara", "sello"])  # elige al azar
    intentos += 1
    print("Lanzamiento", intentos, ":", moneda)

print("¡Salió cara después de", intentos, "intentos!")
