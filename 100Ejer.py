# Mostrar cuenta atrás de 30 a 0 (while) #

# Definimos la clase
class CuentaRegresiva:
    def __init__(self, inicio):
        self.inicio = inicio  # número desde el que empieza la cuenta

    def mostrar(self):
        n = self.inicio
        while n >= 0:
            print(n, end=" ")
            n -= 1


# Crear un objeto de la clase
cuenta = CuentaRegresiva(30)

# Llamar al método para mostrar la cuenta regresiva
cuenta.mostrar()
