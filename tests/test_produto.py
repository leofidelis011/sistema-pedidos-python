
from decimal import Decimal

import pytest

from projeto_final.produto import Produto

def test_adicionar_estoque(mouse):
    mouse.adicionar_estoque(5)

    assert mouse.estoque == 15

def test_adicionar_estoque_quantidade_invalida(mouse):

    with pytest.raises(ValueError):
        mouse.adicionar_estoque(-5)

    assert mouse.estoque == 10

def test_remover_estoque(mouse):

    mouse.remover_estoque(3)

    assert mouse.estoque == 7

def test_remover_estoque_insuficiente(mouse):

    with pytest.raises(ValueError):
        mouse.remover_estoque(15)

    assert mouse.estoque == 10

def test_adicionar_estoque_quantidade_zero(mouse):

    with pytest.raises(ValueError):
        mouse.adicionar_estoque(0)

    assert mouse.estoque == 10

def test_remover_estoque_quantidade_zero(mouse):

    with pytest.raises(ValueError):
        mouse.remover_estoque(0)

    assert mouse.estoque == 10

def test_produto_estoque_inicial_negativo():

    with pytest.raises(ValueError):
        Produto("Logitech A02", 80, -5)

# Não removi esse teste, pois ele verifica o setter, os que estão na lista
# "casos" vão testar a validação DURANTE a criação do produto e não uma alteração posterior,
# que é o caso do setter.

def test_alterar_preco_negativo(mouse):

    with pytest.raises(ValueError):

        mouse.preco = -10

    assert mouse.preco == 80

def test_alterar_estoque_negativo(mouse):

    with pytest.raises(ValueError):
        mouse.estoque = -5

    assert mouse.estoque == 10

casos_invalidos = [
    "abc",
    float("nan"),
    float("inf"),
    float("-inf"),
    -10,
    0,
    Decimal("19.999"),
    Decimal("-10.00"),
    Decimal("NaN"),
    Decimal("Infinity"),
    Decimal("19.9990"),
    Decimal("15.123"),
]

@pytest.mark.parametrize("preco", casos_invalidos)
def test_precos_invalidos(preco):
    with pytest.raises(ValueError):
        Produto("Logitech A02", preco, 10)

casos_validos = [
    (Decimal("19"), Decimal("19")),
    (Decimal("19.9"), Decimal("19.9")),
    (Decimal("19.90"), Decimal("19.90")),
    (Decimal("19.900"), Decimal("19.90")),
    (Decimal("15.120"), Decimal("15.12")),
]


@pytest.mark.parametrize("preco, esperado", casos_validos)
def test_precos_validos(mouse, preco, esperado):

    mouse.preco = preco
    assert mouse.preco == esperado

tipos_invalidos_estoque = [
    "10",
    10.5,
    True,
]
@pytest.mark.parametrize("estoque", tipos_invalidos_estoque)
def test_criacao_do_produto(estoque):

    with pytest.raises(TypeError):
        Produto("Mouse", 80, estoque)

@pytest.mark.parametrize("estoque", tipos_invalidos_estoque)
def test_alteracao_pelo_setter(estoque):

    mouse = Produto("Mouse", 80, 10)
    with pytest.raises(TypeError):
        mouse.estoque = estoque

    assert mouse.estoque == 10

@pytest.mark.parametrize("estoque", tipos_invalidos_estoque)
def test_adicionar_estoque(estoque):

    mouse = Produto("Mouse", 80, 10)
    with pytest.raises(TypeError):
        mouse.adicionar_estoque(estoque)

    assert mouse.estoque == 10

@pytest.mark.parametrize("estoque", tipos_invalidos_estoque)
def test_remover_estoque(estoque):

    mouse = Produto("Mouse", 80, 10)
    with pytest.raises(TypeError):
        mouse.remover_estoque(estoque)

    assert mouse.estoque == 10