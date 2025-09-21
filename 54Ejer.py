# Conversor de monedas con menú (while)# 
opcion = ""
tasa_dolar = 4000  # ejemplo: 1 USD = 4000 COP

while opcion != "3":
    print("\n--- Conversor de monedas ---")
    print("1. COP → USD")
    print("2. USD → COP")
    print("3. Salir")
    opcion = input("Elige: ")

    if opcion == "1":
        pesos = float(input("Pesos colombianos: "))
        print("Equivalente en dólares:", pesos / tasa_dolar)
    elif opcion == "2":
        dolares = float(input("Dólares: "))
        print("Equivalente en pesos:", dolares * tasa_dolar)
