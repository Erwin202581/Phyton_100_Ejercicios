# Menú para ver datos de Erwin (while) #

erwin = {"nombre": "Erwin", "edad": 25, "ciudad": "Bogotá"}
opcion = ""

while opcion != "4":
    print("\n--- Menú de Erwin ---")
    print("1. Ver nombre")
    print("2. Ver edad")
    print("3. Ver ciudad")
    print("4. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        print("Nombre:", erwin["nombre"])
    elif opcion == "2":
        print("Edad:", erwin["edad"])
    elif opcion == "3":
        print("Ciudad:", erwin["ciudad"])
    elif opcion == "4":
        print("Saliendo...")
    else:
        print("Opción inválida")
