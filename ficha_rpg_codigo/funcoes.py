"""FUNÇÕES SIMPLES: contas que não dependem da tela."""

from constantes import ATRIBUTO_BASE


def calcular_modificador(valor_do_atributo: int) -> int:
    """Modificador = quanto o atributo está acima do valor base (ex.: 12 -> +4, porque o atributo base é 8)."""
    return valor_do_atributo - ATRIBUTO_BASE
