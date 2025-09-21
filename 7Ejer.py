# Imprimir la lista de hobbies de Erwin con while #

hobbies = ["Fútbol", "caminar", "Leer", "Música"]
i = 0
nombre = "Erwin"
print("Hobbies de Erwin:")
while i < len(hobbies):  # len() da la cantidad de elementos
    print(hobbies[i])
    i += 1  # avanzar en la lista
print(f"¡Estos son todos los hobbies de {nombre}!")