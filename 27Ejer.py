# Juego de adivinar palabra “Erwin” con letras (while) #
palabra = "Erwin"
adivinado = ""

while adivinado != palabra:
    adivinado = input("Adivina la palabra: ")
    if adivinado != palabra:
        print("Incorrecto, intenta otra vez.")

print("¡Felicidades, adivinaste la palabra", palabra, "!")