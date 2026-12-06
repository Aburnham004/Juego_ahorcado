"""Capa de presentacion: todos los textos que ve el jugador (FormateadorMensajes).

Tenerlos en un solo archivo permite cambiar el idioma o el tono del juego
sin tocar la logica ni el ciclo de la interfaz.
"""
from ahorcado.logica.validador_letra import ResultadoValidacion

TITULO = "=== JUEGO DEL AHORCADO ==="

MENU = """
1. Jugar
2. Ver marcador
3. Salir
"""

DESPEDIDA = "Gracias por jugar. Hasta pronto."


def mensaje_error_validacion(resultado):
    """Texto que se muestra cuando la letra ingresada no es aceptada."""
    if resultado is ResultadoValidacion.NO_ES_LETRA:
        return ">> Ingresa una sola letra (a-z), sin numeros ni simbolos."
    if resultado is ResultadoValidacion.REPETIDA:
        return ">> Esa letra ya la usaste, prueba con otra."
    return ""


def mensaje_jugada(acierto):
    """Texto despues de una letra valida: acerto o fallo."""
    if acierto:
        return ">> Correcto, esa letra esta en la palabra."
    return ">> Esa letra no esta en la palabra."


def mensaje_final(partida):
    """Texto de cierre cuando la partida termina (gano o perdio)."""
    if partida.gano():
        return f"Felicidades, adivinaste la palabra: {partida.palabra}"
    return f"Se acabaron los intentos. La palabra era: {partida.palabra}"


def texto_marcador(victorias, derrotas):
    total = victorias + derrotas
    return f"Partidas jugadas: {total} | Ganadas: {victorias} | Perdidas: {derrotas}"
