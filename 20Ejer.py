# Mostrar elementos de tupla de frutas favoritas con índice en while #
frutas = ("Manzana", "Banano", "Mango")
i = 0
nombre = "Erwin"

print(f"Frutas favoritas de {nombre}:")
while i < len(frutas):
    print(frutas[i])
    i += 1
print(f"¡Estas son todas las frutas favoritas de {nombre}!")