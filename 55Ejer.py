#  Control de notas con for #

notas = {"Python": 4.5, "CSS": 3.8, "html": 5.0}

print("Notas de Erwin:")
for materia, nota in notas.items():
    print(materia, ":", nota)

promedio = sum(notas.values()) / len(notas)
print("Promedio general:", promedio)
