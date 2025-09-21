# Calcular promedio con for #

numeros = [7, 8, 9, 10, 6]
suma = 0

for num in numeros:
    suma += num

promedio = suma / len(numeros)
print("El promedio es:", promedio)
