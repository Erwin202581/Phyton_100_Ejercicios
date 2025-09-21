# Conversor de temperatura en menú (while) #

while True:
    print("\n--- Conversor de Temperatura ---")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")
    print("3. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        c = float(input("Grados Celsius: "))
        f = (c * 9/5) + 32
        print("Equivalen a", f, "°F")
    elif opcion == "2":
        f = float(input("Grados Fahrenheit: "))
        c = (f - 32) * 5/9
        print("Equivalen a", c, "°C")
    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print("Opción inválida")
