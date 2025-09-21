# Recorrer lista y detenerse si encuentra “Erwin” (for) #

nombres = ["Ana", "Luis", "Pedro", "Erwin", "Marta", "Sofía"]

for nombre in nombres:
    print("Revisando:", nombre)
    if nombre == "Erwin":
        print("¡Encontré a Erwin!")
        break  # detenemos el bucle
