"""Capa de presentacion: entrada y salida por consola."""
from ahorcado.presentacion import mensajes
from ahorcado.presentacion.dibujo_ahorcado import dibujar


class InterfazConsola:
    def __init__(self, controlador):
        self._controlador = controlador

    def mostrar_estado(self, partida):
        """CU07: muestra dibujo, palabra oculta, letras usadas e intentos."""
        print(dibujar(partida.fallos))
        print(f"\nPalabra: {partida.palabra_oculta}")
        letras = ", ".join(partida.letras_usadas) if partida.letras_usadas else "-"
        print(f"Letras usadas: {letras}")
        print(f"Intentos restantes: {partida.intentos_restantes}\n")

    def pedir_opcion_menu(self):
        """Repite la pregunta hasta que el jugador escriba 1, 2 o 3."""
        opcion = input("Elige una opcion: ").strip()
        while opcion not in ("1", "2", "3"):
            print(">> Opcion no valida, escribe 1, 2 o 3.")
            opcion = input("Elige una opcion: ").strip()
        return opcion

    def preguntar_jugar_de_nuevo(self):
        """Devuelve True si quiere otra partida y False si quiere volver al menu."""
        while True:
            respuesta = input("Quieres jugar otra vez? (s/n): ").strip().lower()
            if respuesta in ("s", "si"):
                return True
            if respuesta in ("n", "no"):
                return False
            print(">> Responde con s o n.")

    def jugar_partida(self):
        """Una partida completa: se repite el turno hasta ganar o perder."""
        partida = self._controlador.iniciar_partida()

        # Cada vuelta del while es un turno: mostrar, pedir letra y evaluar
        while not partida.terminada():
            self.mostrar_estado(partida)
            entrada = input("Ingresa una letra: ")
            resultado, acierto = self._controlador.procesar_letra(entrada)

            if acierto is None:
                # La letra no paso la validacion: no se gasta ningun intento
                print(mensajes.mensaje_error_validacion(resultado))
            else:
                print(mensajes.mensaje_jugada(acierto))

        # Al salir del while la partida ya termino
        self.mostrar_estado(partida)
        print(mensajes.mensaje_final(partida))
        self._controlador.cerrar_partida()

    def jugar_varias_partidas(self):
        """CU08: mientras el jugador quiera, se empieza una partida nueva."""
        quiere_jugar = True
        while quiere_jugar:
            self.jugar_partida()
            quiere_jugar = self.preguntar_jugar_de_nuevo()

    def mostrar_marcador(self):
        victorias, derrotas = self._controlador.obtener_marcador()
        print(mensajes.texto_marcador(victorias, derrotas))

    def iniciar(self):
        """Menu principal. CU09: la opcion 3 rompe el ciclo y cierra el juego."""
        print(mensajes.TITULO)
        while True:
            print(mensajes.MENU)
            opcion = self.pedir_opcion_menu()

            if opcion == "1":
                self.jugar_varias_partidas()
            elif opcion == "2":
                self.mostrar_marcador()
            else:
                print(mensajes.DESPEDIDA)
                break
