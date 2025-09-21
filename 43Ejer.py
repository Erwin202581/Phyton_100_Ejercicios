# Menú de calculadora (while) #

opcion = ""

while opcion != "5":
    print("\n--- Calculadora ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion in ["1", "2", "3", "4"]:
        a = int(input("Primer número: "))
        b = int(input("Segundo número: "))
        
        if opcion == "1":
            print("Resultado:", a + b)
        elif opcion == "2":
            print("Resultado:", a - b)
        elif opcion == "3":
            print("Resultado:", a * b)
        elif opcion == "4":
            if b != 0:
                print("Resultado:", a / b)
            else:
                print("Error: división entre 0")
    elif opcion == "5":
        print("Saliendo...")
    else:
        print("Opción inválida")
