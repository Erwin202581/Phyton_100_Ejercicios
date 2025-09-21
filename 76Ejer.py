# Cajero automático (while) #

saldo = 1000

while True:
    print("\n--- Cajero Automático ---")
    print("1. Consultar saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        print("Saldo actual:", saldo)
    elif opcion == "2":
        monto = int(input("¿Cuánto deseas depositar?: "))
        saldo += monto
    elif opcion == "3":
        monto = int(input("¿Cuánto deseas retirar?: "))
        if monto <= saldo:
            saldo -= monto
        else:
            print("Fondos insuficientes")
    elif opcion == "4":
        print("Saliendo...")
        break
    else:
        print("Opción inválida")
