"""Funcoes de calculo usadas pela aplicacao web."""


def juros_compostos(principal: float, taxa: float, periodos: int) -> float:
    """Calcula o montante final de uma aplicacao com juros compostos.

    Formula usada: M = P * (1 + i) ** n
    P = valor principal, i = taxa e n = quantidade de periodos.
    """
    if principal < 0:
        raise ValueError("principal nao pode ser negativo")
    if periodos < 0:
        raise ValueError("periodos nao pode ser negativo")

    montante = principal * (1 + taxa) ** periodos
    return round(montante, 2)


def soma(a: float, b: float) -> float:
    """Retorna a soma de dois valores."""
    return a + b
