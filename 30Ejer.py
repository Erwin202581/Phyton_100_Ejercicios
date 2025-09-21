# Piedra, papel o tijera hasta que alguien gane 3 rondas (while) #
import random

opciones = ["piedra", "papel", "tijera"]
puntos_jugador = 0
puntos_computadora = 0

while puntos_jugador < 3 and puntos_computadora < 3:
    jugador = input("Elige piedra, papel o tijera: ")
    computadora = random.choice(opciones)
    print("Computadora eligió:", computadora)

    if jugador == computadora:
        print("Empate")
    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):
        print("Erwin gana esta ronda")
        puntos_jugador += 1
    else:
        print("Computadora gana esta ronda")
        puntos_computadora += 1

print("Marcador final → Erwin:", puntos_jugador, "Computadora:", puntos_computadora)
