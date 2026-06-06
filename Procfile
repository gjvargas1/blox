"""Testes unitarios da regra de negocio."""

import pytest

from src.calculadora import juros_compostos, soma


def test_juros_simples_um_periodo():
    assert juros_compostos(1000, 0.05, 1) == 1050.0


def test_juros_doze_periodos():
    assert juros_compostos(1000, 0.05, 12) == 1795.86


def test_principal_zero():
    assert juros_compostos(0, 0.05, 12) == 0.0


def test_periodo_zero_retorna_principal():
    assert juros_compostos(1000, 0.05, 0) == 1000.0


def test_taxa_zero_retorna_principal():
    assert juros_compostos(1000, 0, 12) == 1000.0


def test_principal_negativo_levanta_erro():
    with pytest.raises(ValueError, match="principal nao pode ser negativo"):
        juros_compostos(-1, 0.05, 12)


def test_periodo_negativo_levanta_erro():
    with pytest.raises(ValueError, match="periodos nao pode ser negativo"):
        juros_compostos(1000, 0.05, -1)


@pytest.mark.parametrize(
    ("a", "b", "esperado"),
    [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
    ],
)
def test_soma(a, b, esperado):
    assert soma(a, b) == esperado
