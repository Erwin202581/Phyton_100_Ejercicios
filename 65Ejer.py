# Buscar número máximo en lista con for #

numeros = [12, 45, 67, 23, 89, 34]
maximo = numeros[0]  # asumimos que el primero es el mayor

for num in numeros:
    if num > maximo:
        maximo = num

print("El número máximo es:", maximo)
