# Mostrar lista de compras de Erwin con índice while #

compras = ["Pan", "Leche", "Arroz", "Huevos"]
i = 0
nombre = "Erwin"
print(f"Lista de compras de {nombre}:")
while i < len(compras):
    print(f"{i+1}. {compras[i]}")  # mostramos número y producto
    i += 1
    