# Pedir frase y contar vocales con for #

frase = input("Escribe una frase: ")
vocales = "aeiouAEIOU"
contador = 0

for letra in frase:
    if letra in vocales:
        contador += 1

print("Cantidad de vocales:", contador)
# Explicación: se revisa letra por letra y se cuenta si es una vocal. #
