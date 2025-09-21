

class CuadradoAsteriscos:
    def __init__(self, lado):
        self.lado = lado  # longitud del lado del cuadrado

    def mostrar(self):
        for i in range(self.lado):
            print("*" * self.lado)


# Crear un objeto de la clase
cuadrado = CuadradoAsteriscos(5)

# Llamar al método para mostrar el cuadrado
cuadrado.mostrar()
