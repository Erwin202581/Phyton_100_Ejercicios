# Reemplazar vocales por * con for #

palabra = "Erwin"
vocales = "aeiouAEIOU"
nueva = ""

for letra in palabra:
    if letra in vocales:
        nueva += "*"
    else:
        nueva += letra

print("Palabra modificada:", nueva)
