# Juego de secuencia de memoria (for) #

secuencia = [3, 5, 7, 9]
print("Recuerda esta secuencia:", secuencia)

respuesta = []
for i in range(len(secuencia)):
    num = int(input(f"Ingrese el número {i+1}: "))
    respuesta.append(num)

if respuesta == secuencia:
    print("¡Correcto! Memoria perfecta")
else:
    print("Incorrecto. La secuencia era:", secuencia)
