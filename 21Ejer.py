# Mostrar números del 1 al 20 y resaltar los pares con for #

for i in range(1, 21):  # del 1 al 20
    if i % 2 == 0:  # condición: número par
        print(i, "es par")
    else:
        print(i, "es impar")
print("¡Estos son todos los números del 1 al 20!")