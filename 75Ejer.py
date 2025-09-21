# Mostrar cuántas veces aparece la letra “e” en un texto (for) #

texto = input("Escribe un texto: ")
contador = 0

for letra in texto:
    if letra.lower() == "e":
        contador += 1

print("La letra 'e' aparece", contador, "veces")
