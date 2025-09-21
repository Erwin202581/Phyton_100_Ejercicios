import time

# Definimos la clase
class Temporizador:
    def __init__(self, limite):
        self.limite = limite  # hasta dónde va a contar

    def iniciar(self):
        segundo = 1
        while segundo <= self.limite:
            print("Segundo:", segundo)
            time.sleep(1)  # espera real de 1 segundo
            segundo += 1


# Creamos un objeto de la clase
mi_temporizador = Temporizador(5)

# Llamamos al método para que funcione
mi_temporizador.iniciar()