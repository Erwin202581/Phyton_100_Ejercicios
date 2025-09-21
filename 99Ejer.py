# Mostrar lista de 20 números al revés (for) #

# Definimos la clase
class ListaInversa:
    def __init__(self, numeros):
        self.numeros = numeros  # lista de números

    def mostrar(self):
        for i in range(len(self.numeros) - 1, -1, -1):
            print(self.numeros[i], end=" ")


# Crear la lista de números
numeros = list(range(1, 21))

# Crear un objeto de la clase
lista = ListaInversa(numeros)

# Llamar al método para mostrar en orden inverso
lista.mostrar()
