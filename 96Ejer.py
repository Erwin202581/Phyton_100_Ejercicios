# Pedir número y mostrar divisores (for) #

# Definimos la clase
class Divisores:
    def __init__(self, numero):
        self.numero = numero  # número al que se le van a buscar divisores

    def mostrar(self):
        print("Divisores de", self.numero, ":")
        for i in range(1, self.numero + 1):
            if self.numero % i == 0:
                print(i, end=" ")


# Pedir número al usuario
n = int(input("Escribe un número: "))

# Crear objeto de la clase
mi_numero = Divisores(n)

# Mostrar divisores
mi_numero.mostrar()
