# Mostrar tabla de multiplicar de 1 a 10 (for anidado) #
# Definimos la clase
class TablasMultiplicar:
    def __init__(self, limite):
        self.limite = limite  # hasta qué número generar tablas

    def mostrar(self):
        for i in range(1, self.limite + 1):  # número base
            for j in range(1, 11):  # multiplicador
                print(i, "x", j, "=", i * j)
            print("-----------")  # separador


# Crear un objeto de la clase
tablas = TablasMultiplicar(10)

# Llamar al método para mostrar las tablas
tablas.mostrar()
