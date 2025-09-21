# Calcular potencia con multiplicaciones en for #

# Definimos la clase
class Potencia:
    def __init__(self, base, exponente):
        self.base = base
        self.exponente = exponente

    def calcular(self):
        resultado = 1
        for i in range(self.exponente):
            resultado *= self.base
        return resultado

    def mostrar(self):
        print(self.base, "elevado a", self.exponente, "es:", self.calcular())


# Crear un objeto de la clase
potencia = Potencia(3, 4)

# Mostrar el resultado
potencia.mostrar()
