# Definimos la clase
class TrianguloAsteriscos:
    def __init__(self, filas):
        self.filas = filas  # número de filas del triángulo

    def mostrar(self):
        for i in range(1, self.filas + 1):
            print("*" * i)


# Crear un objeto de la clase
triangulo = TrianguloAsteriscos(5)

# Llamar al método para mostrar el triángulo
triangulo.mostrar()
