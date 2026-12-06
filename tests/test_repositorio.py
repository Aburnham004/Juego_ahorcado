import os
import tempfile
import unittest

from ahorcado.datos.repositorio_palabras import RepositorioPalabras


class TestRepositorio(unittest.TestCase):
    def _archivo_temporal(self, contenido):
        archivo = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
        archivo.write(contenido)
        archivo.close()
        self.addCleanup(os.remove, archivo.name)
        return archivo.name

    def test_carga_palabras_en_mayusculas(self):
        ruta = self._archivo_temporal("casa\n\nperro\n")
        repo = RepositorioPalabras(ruta)
        repo.cargar()
        self.assertIn(repo.obtener_aleatoria(), ("CASA", "PERRO"))

    def test_archivo_inexistente(self):
        with self.assertRaises(FileNotFoundError):
            RepositorioPalabras("no_existe.txt").cargar()

    def test_archivo_vacio(self):
        ruta = self._archivo_temporal("\n\n")
        with self.assertRaises(ValueError):
            RepositorioPalabras(ruta).cargar()


if __name__ == "__main__":
    unittest.main()
