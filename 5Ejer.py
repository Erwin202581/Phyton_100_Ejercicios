# Pedir letras al usuario hasta que forme la palabra "Erwin" con while #
palabra = ""
nombre = "Erwin"
while palabra != nombre: # Se repite mientras no coincida con "Erwin" #
    letra = input("Escribe una letra: ")
    palabra += letra # concatenamos letra a palabra
print("Hasta ahora llevas:", palabra)

print(f"Correcto, escribiste la palabra {nombre}")