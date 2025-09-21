# Recorrer lista de edades mayor que la edad de Erwin y mostrar solo los mayores a 43 con for #
edades = [35, 42, 28, 50, 39, 45]
nombre = "Erwin"
for n in edades:
    if n > 43:
        print(n, "es mayor que la edad de", nombre)
print("¡Estos son todos los números mayores que la edad de", nombre, "!")