# Repetir saludo hasta que el usuario escriba “no” (while) #

respuesta = "sí"

while respuesta.lower() != "no":
    print("¡Hola Erwin! ")
    respuesta = input("¿Quieres que te salude otra vez? (sí/no): ")
