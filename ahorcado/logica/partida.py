"""Capa de logica: estado de una partida del Ahorcado."""

MAX_INTENTOS = 6


class Partida:
    """Guarda el estado: palabra secreta, letras usadas e intentos."""

    def __init__(self, palabra, max_intentos=MAX_INTENTOS):
        self.palabra = palabra.upper()
        self.max_intentos = max_intentos
        self.letras_usadas = []
        self.fallos = 0

    @property
    def intentos_restantes(self):
        return self.max_intentos - self.fallos

    @property
    def palabra_oculta(self):
        """Palabra con guiones en las letras aun no descubiertas."""
        return " ".join(l if l in self.letras_usadas else "_" for l in self.palabra)

    def ya_usada(self, letra):
        return letra.upper() in self.letras_usadas

    def registrar_letra(self, letra):
        """CU05: Actualizar estado. Devuelve True si la letra esta en la palabra."""
        letra = letra.upper()
        self.letras_usadas.append(letra)
        if letra in self.palabra:
            return True
        self.fallos += 1
        return False

    def gano(self):
        return all(l in self.letras_usadas for l in self.palabra)

    def perdio(self):
        return self.fallos >= self.max_intentos

    def terminada(self):
        """CU06: la partida termina al ganar o al perder."""
        return self.gano() or self.perdio()
