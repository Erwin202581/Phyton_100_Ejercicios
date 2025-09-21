# Contar cuántos números mayores a 50 (for) #

numeros = [20, 51, 80, 33, 99, 100, 45]
mayores = 0

for num in numeros:
    if num > 50:
        mayores += 1

print("Números mayores a 50:", mayores)
