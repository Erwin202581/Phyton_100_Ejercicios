# Imprimir números del 1 al 20 y escribir “Erwin” en los múltiplos de 5 #
nombre = "Erwin"
for i in range(1, 21):
    if i % 5 == 0:
        print(i, "→", nombre)
    else:
        print(i)
print("¡Estos son todos los números del 1 al 20!")