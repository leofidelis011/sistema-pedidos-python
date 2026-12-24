
import pytest
from projeto_final.produto import Produto

def test_adicionar_estoque():
    mouse = Produto("Logitech A02", 80, 10)
    mouse.adicionar_estoque(5)

    assert mouse.estoque == 15

def test_adicionar_estoque_quantidade_invalida():
    mouse = Produto("Logitech A02", 80, 10)

    with pytest.raises(ValueError):
        mouse.adicionar_estoque(-5)

    assert mouse.estoque == 10

def test_remover_estoque():
    mouse = Produto("Logitech A02", 80, 10)

    mouse.remover_estoque(3)

    assert mouse.estoque == 7

def test_remover_estoque_insuficiente():
    mouse = Produto("Logitech A02", 80, 10)

    with pytest.raises(ValueError):
        mouse.remover_estoque(15)

    assert mouse.estoque == 10

def test_adicionar_estoque_quantidade_zero():
    mouse = Produto("Logitech A02", 80, 10)
    with pytest.raises(ValueError):
        mouse.adicionar_estoque(0)

    assert mouse.estoque == 10

def test_remover_estoque_quantidade_zero():
    mouse = Produto("Logitech A02", 80, 10)

    with pytest.raises(ValueError):
        mouse.remover_estoque(0)

    assert mouse.estoque == 10

def test_produto_estoque_inicial_negativo():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 80, -5)

def test_produto_preco_negativo():
    
    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", -80, 10)

def test_produto_preco_zero():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 0, 10)

def test_alterar_preco_negativo():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 80, 10)

        mouse.preco = -10

    assert mouse.preco == 80

def test_alterar_estoque_negativo():
    
    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 80, 10)
        mouse.estoque = -5

    assert mouse.estoque == 10

def test_preco_infinito():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", float("inf"), 10)

def test_preco_infinito_negativo():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", float("-inf"), 10)

def test_preco_nan():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", float("nan"), 10)

def test_preco_string():

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", "abc", 10)
