# Pedir edad hasta que sea mayor de 18 (while) #
edad = 0
nombre = "Erwin"
while edad <= 40:  # repetir hasta que sea mayor
    edad = int(input(f"Escribe la edad de {nombre}: "))

print(f"¡Correcto! {nombre} es mayor de 40.")
