"""Capa de logica: validacion de la entrada del jugador (CU04)."""
from enum import Enum


class ResultadoValidacion(Enum):
    VALIDA = "valida"
    NO_ES_LETRA = "no_es_letra"
    REPETIDA = "repetida"


def validar_letra(entrada, letras_usadas):
    """Comprueba que la entrada sea una sola letra (a-z) y que no se haya usado."""
    entrada = entrada.strip().upper()
    if len(entrada) != 1 or not (entrada.isascii() and entrada.isalpha()):
        return ResultadoValidacion.NO_ES_LETRA
    if entrada in letras_usadas:
        return ResultadoValidacion.REPETIDA
    return ResultadoValidacion.VALIDA
