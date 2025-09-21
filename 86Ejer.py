# Generador de contraseña letra por letra (for) #


import random
import string

contraseña = ""

for i in range(8):  # longitud de 8 caracteres
    letra = random.choice(string.ascii_letters + string.digits)
    contraseña += letra

print("Contraseña generada:", contraseña)

