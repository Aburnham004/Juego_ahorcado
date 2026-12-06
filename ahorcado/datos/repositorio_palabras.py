"""Capa de datos: carga las palabras desde un archivo y entrega una al azar."""
import random
from pathlib import Path


class RepositorioPalabras:
    """Lee el banco de palabras (una por linea) y elige una al azar."""

    def __init__(self, ruta_archivo):
        self._ruta = Path(ruta_archivo)
        self._palabras = []

    def cargar(self):
        """Carga las palabras del archivo en memoria (en mayusculas)."""
        if not self._ruta.exists():
            raise FileNotFoundError(f"No se encontro el banco de palabras: {self._ruta}")
        with open(self._ruta, encoding="utf-8") as archivo:
            self._palabras = [linea.strip().upper() for linea in archivo if linea.strip()]
        if not self._palabras:
            raise ValueError("El banco de palabras esta vacio.")

    def obtener_aleatoria(self):
        """Devuelve una palabra al azar (CU02: Seleccionar palabra secreta)."""
        if not self._palabras:
            self.cargar()
        return random.choice(self._palabras)
