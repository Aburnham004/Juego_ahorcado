"""Capa de logica: coordina el flujo del juego entre interfaz, reglas y datos."""
from ahorcado.logica.partida import Partida
from ahorcado.logica.validador_letra import ResultadoValidacion, validar_letra


class ControladorJuego:
    """Une la capa de presentacion con las reglas y el repositorio de palabras."""

    def __init__(self, repositorio):
        self._repositorio = repositorio
        self.partida = None
        # El marcador vive aqui para que se conserve entre partidas
        self.victorias = 0
        self.derrotas = 0

    def iniciar_partida(self):
        """CU01: Iniciar partida (incluye CU02: seleccionar palabra secreta).

        Tambien sirve para CU08 (reiniciar): simplemente crea una partida nueva.
        """
        palabra = self._repositorio.obtener_aleatoria()
        self.partida = Partida(palabra)
        return self.partida

    def procesar_letra(self, entrada):
        """CU03: Adivinar letra (incluye CU04: validar letra).

        Devuelve (resultado_validacion, acierto). 'acierto' es None cuando la
        entrada no era valida; en ese caso la partida no se modifica.
        """
        resultado = validar_letra(entrada, self.partida.letras_usadas)
        if resultado is not ResultadoValidacion.VALIDA:
            return resultado, None
        acierto = self.partida.registrar_letra(entrada.strip())
        return resultado, acierto

    def cerrar_partida(self):
        """CU06: se llama una sola vez al terminar, para actualizar el marcador."""
        if self.partida.gano():
            self.victorias += 1
        elif self.partida.perdio():
            self.derrotas += 1

    def obtener_marcador(self):
        return self.victorias, self.derrotas
