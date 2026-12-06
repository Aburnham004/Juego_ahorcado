import unittest

from ahorcado.logica.partida import Partida


class TestPartida(unittest.TestCase):
    def test_palabra_oculta_inicial(self):
        self.assertEqual(Partida("casa").palabra_oculta, "_ _ _ _")

    def test_acierto_revela_todas_las_posiciones(self):
        p = Partida("CASA")
        self.assertTrue(p.registrar_letra("a"))
        self.assertEqual(p.palabra_oculta, "_ A _ A")
        self.assertEqual(p.fallos, 0)

    def test_fallo_descuenta_intento(self):
        p = Partida("CASA")
        self.assertFalse(p.registrar_letra("Z"))
        self.assertEqual(p.intentos_restantes, 5)

    def test_gana_al_completar_la_palabra(self):
        p = Partida("SOL")
        for letra in "SOL":
            p.registrar_letra(letra)
        self.assertTrue(p.gano())
        self.assertTrue(p.terminada())

    def test_pierde_al_agotar_intentos(self):
        p = Partida("SOL")
        for letra in "ABCDEF":
            p.registrar_letra(letra)
        self.assertTrue(p.perdio())
        self.assertFalse(p.gano())


if __name__ == "__main__":
    unittest.main()
