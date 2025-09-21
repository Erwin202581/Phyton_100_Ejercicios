# Crear lista de 5 listas y recorrer todas (for anidado) #

listas = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    ["Erwin", "Ana"],
    ["A", "B", "C"]
]

for sublista in listas:
    for elemento in sublista:
        print(elemento)
