# Menú de lista de tareas (while) #

tareas = []
opcion = ""

while opcion != "3":
    print("\n--- Lista de tareas ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        tarea = input("Escribe la nueva tarea: ")
        tareas.append(tarea)
        print("Tarea agregada.")
    elif opcion == "2":
        print("Tareas actuales:")
        for i, t in enumerate(tareas, 1):
            print(i, "-", t)
    elif opcion == "3":
        print("Saliendo...")
    else:
        print("Opción inválida")
