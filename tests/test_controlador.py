import unittest

from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.logica.validador_letra import ResultadoValidacion


class RepositorioFalso:
    """Palabra fija para que las pruebas no dependan del azar."""

    def obtener_aleatoria(self):
        return "SOL"


class TestControlador(unittest.TestCase):
    def setUp(self):
        self.controlador = ControladorJuego(RepositorioFalso())
        self.controlador.iniciar_partida()

    def test_iniciar_partida_crea_partida_nueva(self):
        self.assertEqual(self.controlador.partida.palabra, "SOL")
        self.assertEqual(self.controlador.partida.fallos, 0)

    def test_letra_invalida_no_cambia_la_partida(self):
        resultado, acierto = self.controlador.procesar_letra("5")
        self.assertIs(resultado, ResultadoValidacion.NO_ES_LETRA)
        self.assertIsNone(acierto)
        self.assertEqual(self.controlador.partida.letras_usadas, [])

    def test_letra_repetida_no_descuenta_intentos(self):
        self.controlador.procesar_letra("z")
        self.controlador.procesar_letra("z")
        self.assertEqual(self.controlador.partida.fallos, 1)

    def test_marcador_suma_victoria(self):
        for letra in "SOL":
            self.controlador.procesar_letra(letra)
        self.controlador.cerrar_partida()
        self.assertEqual(self.controlador.obtener_marcador(), (1, 0))

    def test_marcador_suma_derrota(self):
        for letra in "ABCDEF":
            self.controlador.procesar_letra(letra)
        self.controlador.cerrar_partida()
        self.assertEqual(self.controlador.obtener_marcador(), (0, 1))

    def test_reiniciar_deja_partida_limpia_y_conserva_marcador(self):
        for letra in "SOL":
            self.controlador.procesar_letra(letra)
        self.controlador.cerrar_partida()
        self.controlador.iniciar_partida()
        self.assertEqual(self.controlador.partida.letras_usadas, [])
        self.assertEqual(self.controlador.obtener_marcador(), (1, 0))


if __name__ == "__main__":
    unittest.main()
