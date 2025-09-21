# Mostrar serie de Fibonacci hasta 10 elementos (while) #

a, b = 0, 1
contador = 0

print("Serie Fibonacci (10 elementos):")
while contador < 10:
    print(a)
    a, b = b, a + b
    contador += 1
