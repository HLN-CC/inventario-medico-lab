import pytest

from inventario import actualizar_existencia


def test_entrada():
    assert actualizar_existencia(10, 5) == 15


def test_salida():
    assert actualizar_existencia(10, -4) == 6


def test_existencia_negativa():
    with pytest.raises(ValueError):
        actualizar_existencia(10, -11)
