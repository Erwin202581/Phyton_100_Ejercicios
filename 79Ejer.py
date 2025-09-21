# Registro de calificaciones (for) #

estudiantes = {"Erwin": [4.0, 3.5, 4.5], "Katerine": [5.0, 4.0, 4.8]}

for nombre, notas in estudiantes.items():
    promedio = sum(notas) / len(notas)
    print(nombre, "tiene promedio de:", round(promedio, 2))
