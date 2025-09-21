# Mostrar números primos del 1 al 50 (for) #


class NumerosPrimos:
    def __init__(self, limite):
        self.limite = limite  # hasta qué número buscar primos

    def mostrar(self):
        for num in range(2, self.limite + 1):
            es_primo = True
            for i in range(2, num):
                if num % i == 0:
                    es_primo = False
                    break
            if es_primo:
                print(num, end=" ")


# Crear un objeto de la clase
primos = NumerosPrimos(50)

# Llamar al método para mostrar los números primos
primos.mostrar()
