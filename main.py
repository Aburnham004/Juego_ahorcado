"""Punto de entrada del Juego del Ahorcado"""
from pathlib import Path

from ahorcado.datos.repositorio_palabras import RepositorioPalabras
from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.presentacion.interfaz_consola import InterfazConsola

RUTA_PALABRAS = Path(__file__).parent / "data" / "palabras.txt"


def main():
    repositorio = RepositorioPalabras(RUTA_PALABRAS)
    controlador = ControladorJuego(repositorio)
    InterfazConsola(controlador).jugar()


if __name__ == "__main__":
    main()
