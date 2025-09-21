# Recorrer tupla de coordenadas con for #

coordenadas = ((3, 5), (7, 2), (9, 8))
nombre = "Erwin"
print(f"Coordenadas para llegar a la casa de {nombre}:")
for x, y in coordenadas:  # desempaquetamos tuplas
    print(f"X: {x}, Y: {y}")
