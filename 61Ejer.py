# Contar cuántos números pares hay en una lista (for) #

numeros = [10, 15, 22, 33, 40, 55, 60]
contador_pares = 0

for num in numeros:
    if num % 2 == 0:  # si el residuo de dividir entre 2 es 0, es par
        contador_pares += 1

print("Cantidad de números pares:", contador_pares)
