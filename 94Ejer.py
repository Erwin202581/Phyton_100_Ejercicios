## Definimos la clase

class PiramideNumeros:
    def __init__(self, filas):
        self.filas = filas  # número de filas de la pirámide

    def mostrar(self):
        for i in range(1, self.filas + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()  # salto de línea al terminar cada fila


# Crear un objeto de la clase
piramide = PiramideNumeros(5)

# Llamar al método para mostrar la pirámide
piramide.mostrar()
