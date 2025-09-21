# Mostrar contactos de Erwin hasta que el usuario diga “stop” (while) #

contactos = {"Ana": "1234", "Luis": "5678", "Carlos": "9101"}
nombres = list(contactos.keys())
i = 0

while i < len(nombres):
    print(nombres[i], ":", contactos[nombres[i]])
    i += 1
    opcion = input("Escribe 'stop' para salir o Enter para continuar: ")
    if opcion == "stop":
        break
print("¡Has salido de la lista de contactos!")
