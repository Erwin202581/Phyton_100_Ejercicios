# Calculadora de IMC (for) #

personas = [("Erwin", 65, 1.68), ("Ana", 60, 1.65)]  
# formato: (nombre, peso en kg, altura en m)

for persona in personas:
    nombre, peso, altura = persona
    imc = peso / (altura ** 2)
    print(nombre, "tiene un IMC de:", round(imc, 2))
