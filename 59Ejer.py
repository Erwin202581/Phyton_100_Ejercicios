# Juego de ordenar letras de “Erwin” (for) #

letras = list("Erwin")
desordenadas = ["w", "E", "r", "i", "n"]

print("Ordena las letras:", desordenadas)
respuesta = []
for i in range(len(letras)):
    letra = input("Letra en posición " + str(i+1) + ": ")
    respuesta.append(letra)

if respuesta == letras:
    print("¡Correcto! La palabra es Erwin")
else:
    print("Incorrecto. La palabra correcta era:", letras)
