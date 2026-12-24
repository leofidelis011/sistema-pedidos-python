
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

def test_alterar_preco_negativo(): #Não removi esse teste, pois ele verifica o setter, os que estão na lista 
                                   #"casos" vão testar a validação DURANTE a criação do produto e não uma alteração posterior, que é o caso do setter.

    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 80, 10)

        mouse.preco = -10

    assert mouse.preco == 80

def test_alterar_estoque_negativo():
    
    with pytest.raises(ValueError):
        mouse = Produto("Logitech A02", 80, 10)
        mouse.estoque = -5

    assert mouse.estoque == 10

casos = [
    ("abc", "Apenas números!"),
    (float("nan"), "O preço deve ser finito!"),
    (float("inf"), "O preço deve ser finito!"),
    (float("-inf"), "O preço deve ser finito!"),
    (-10, "O preço deve ser maior que zero!"),
    (0, "O preço deve ser maior que zero!")
]

@pytest.mark.parametrize("preco, mensagem", casos)
def test_precos_invalidos(preco, mensagem):
    with pytest.raises(ValueError, match=mensagem):
        Produto("Logitech A02", preco, 10)