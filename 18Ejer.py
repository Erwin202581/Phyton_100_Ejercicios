# Pedir al usuario que adivine un color de la tupla usando while #

colores = ("Rojo", "Azul", "Verde")
adivinado = ""
nombre = "Erwin"
while adivinado not in colores:
    adivinado = input(f"Adivina un color favorito de {nombre}: ")

print(f"¡Correcto, {adivinado} es uno de los colores favoritos de {nombre}!")
