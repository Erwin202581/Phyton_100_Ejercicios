# Promedio calificaciones de Erwin con for #

calificaciones = [10, 8, 9, 7]
promedio = 0
nombre = "Erwin"

for nota in calificaciones:
    promedio += nota / 4  # acumulamos en la variable promedio

print(f"El promedio de las calificaciones de {nombre} es:", promedio)
