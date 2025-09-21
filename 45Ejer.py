# Menú de juegos (while) #

opcion = ""

while opcion != "3":
    print("\n--- Menú de juegos ---")
    print("1. Adivinar número")
    print("2. Mostrar palabra invertida (Erwin)")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        numero = 7
        intento = int(input("Adivina el número (1-10): "))
        if intento == numero:
            print("¡Correcto!")
        else:
            print("Incorrecto, el número era", numero)
    elif opcion == "2":
        palabra = "Erwin"
        print("Invertida:", palabra[::-1])
    elif opcion == "3":
        print("Saliendo...")
    else:
        print("Opción inválida")
