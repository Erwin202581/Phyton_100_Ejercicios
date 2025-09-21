# Mostrar letras de “Erwin” hasta encontrar la “w” (while) #

palabra = "Erwinjoya"
i = 0

while i < len(palabra):
    if palabra[i] == "j":
        break
    print(palabra[i])
    i += 1
