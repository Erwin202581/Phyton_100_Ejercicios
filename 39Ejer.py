# Contar cuántas vocales hay en “Erwin” (for) #

palabra = "Erwin_Joya_Pulido"
vocales = "aeiouAEIOU"
contador = 0

for letra in palabra:
    if letra in vocales:
        contador += 1

print("Cantidad de vocales en Erwin:", contador)
