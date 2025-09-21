# Juego de trivia con 5 preguntas (for) #

preguntas = {
    "Capital de Colombia": "Bogotá",
    "2 + 2": "4",
    "Nombre del lenguaje que usamos": "Python",
    "Nombre que estamos usando en los ejercicios": "Erwin",
    "Planeta rojo": "Marte"
}

puntaje = 0
for pregunta, respuesta in preguntas.items():
    r = input(pregunta + ": ")
    if r.strip().lower() == respuesta.lower():
        puntaje += 1

print("Puntaje final:", puntaje, "de", len(preguntas))
