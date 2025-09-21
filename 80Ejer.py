# Simulador de reloj hasta 10 segundos (while) #

import time

segundos = 1

while segundos <= 10:
    print("Segundo:", segundos)
    time.sleep(1)  # espera 1 segundo real
    segundos += 1
