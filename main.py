"""Punto de entrada del Juego del Ahorcado (consola)."""
from pathlib import Path

from ahorcado.datos.repositorio_palabras import RepositorioPalabras
from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.presentacion.interfaz_consola import InterfazConsola

RUTA_PALABRAS = Path(__file__).parent / "data" / "palabras.txt"


def main():
    repositorio = RepositorioPalabras(RUTA_PALABRAS)
    try:
        repositorio.cargar()
    except (FileNotFoundError, ValueError) as error:
        print(f"No se pudo iniciar el juego: {error}")
        return

    controlador = ControladorJuego(repositorio)
    interfaz = InterfazConsola(controlador)
    try:
        interfaz.iniciar()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: se cierra sin mostrar una ventana de error
        print("\nJuego cerrado.")


if __name__ == "__main__":
    main()
