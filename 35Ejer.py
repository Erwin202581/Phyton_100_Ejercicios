# Contar cuántas vocales tiene “Erwin” (for) #

palabra = "Erwin"
vocales = "aeiouAEIOU"
contador = 0

for letra in palabra:
    if letra in vocales:
        contador += 1

print("La palabra", palabra, "tiene", contador, "vocal(es)")
# Se recorre la palabra y se suma cuando la letra es vocal.#