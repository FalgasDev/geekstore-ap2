import pytest
from main import calcular_desconto, processar_pedido


def test_desconto_valido():

    resultado = calcular_desconto(200, "GEEK20")

    assert resultado == 160


def test_sem_desconto():

    resultado = calcular_desconto(200, "INVALIDO")

    assert resultado == 200


def test_processar_pedido_valor_zero():

    from unittest.mock import Mock

    gateway = Mock()

    with pytest.raises(ValueError):

        processar_pedido(0, "1234", gateway)
