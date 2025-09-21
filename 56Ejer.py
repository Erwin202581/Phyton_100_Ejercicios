# Juego del ahorcado con “Erwin” (while) #

palabra = "Erwin"
oculta = ["_"] * len(palabra)
vidas = 5

while "_" in oculta and vidas > 0:
    print(" ".join(oculta))
    letra = input("Adivina una letra: ")

    if letra in palabra:
        for i in range(len(palabra)):
            if palabra[i] == letra:
                oculta[i] = letra
    else:
        vidas -= 1
        print("Fallaste, vidas restantes:", vidas)

if "_" not in oculta:
    print("¡Ganaste! La palabra era", palabra)
else:
    print("Perdiste. La palabra era", palabra)
