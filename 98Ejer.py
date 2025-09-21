# Buscar palabra en lista de frases (for) #

# Definimos la clase
class Buscador:
    def __init__(self, frases, palabra):
        self.frases = frases      # lista de frases
        self.palabra = palabra    # palabra a buscar

    def buscar(self):
        encontrado = False
        for frase in self.frases:
            if self.palabra in frase:
                print("Encontré la palabra en:", frase)
                encontrado = True
        if not encontrado:
            print("No se encontró la palabra")
            

# Lista de frases y palabra a buscar
frases = ["Hola Erwin", "Python es divertido", "Me gusta programar"]
buscar = "Erwin"

# Crear objeto de la clase
buscador = Buscador(frases, buscar)

# Llamar al método para realizar la búsqueda
buscador.buscar()
