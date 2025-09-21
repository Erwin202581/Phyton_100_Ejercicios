# Agenda de contactos con búsqueda (while) #

agenda = {"Ana": "1234", "Luis": "5678", "Erwin": "9999"}
opcion = ""

while opcion != "2":
    print("\n--- Agenda ---")
    print("1. Buscar contacto")
    print("2. Salir")
    opcion = input("Elige: ")

    if opcion == "1":
        nombre = input("Nombre a buscar: ")
        if nombre in agenda:
            print(nombre, "→", agenda[nombre])
        else:
            print("Contacto no encontrado")
    elif opcion == "2":
        print("Cerrando agenda...")
