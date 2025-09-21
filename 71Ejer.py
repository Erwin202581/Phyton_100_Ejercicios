# Pedir frase y mostrar cada palabra con for #

frase = input("Escribe una frase: ")
palabras = frase.split()  # divide la frase en palabras

for palabra in palabras:
    print(palabra)
