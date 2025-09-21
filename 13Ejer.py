# Mostrar materias y notas de Erwin con for #

notas = {"Programación": 9, "Comunicación": 8, "Frontend": 10}
alumno = "Erwin"
print(f"Notas de {alumno}:")
for materia, nota in notas.items():  # items() da clave y valor
    print(materia, ":", nota)
