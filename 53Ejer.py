# Calculadora de promedio con for #

notas = [4.5, 3.8, 5.0, 4.2]
suma = 0

for n in notas:
    suma += n

promedio = suma / len(notas)
print("Notas:", notas)
print("Promedio:", promedio)
