
from decimal import Decimal
import pytest
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

def test_adicionar_produto():

    mouse = Produto("Logitech A02", 80, 10)
    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    assert pedido1.produtos[0][1] == 2 
    assert pedido1.produtos[0][0] is mouse

def test_adicionar_produto_quantidade_invalida():

    mouse = Produto("Logitech A02", 80, 10)
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)
    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, -2)

def test_adicionar_produto_tipo_invalido():
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)
    with pytest.raises(TypeError):
        pedido1.adicionar_produto("Mouse", 2)

def test_adicionar_produto_existente():
    mouse = Produto("Logitech A02", 80, 10)
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(mouse, 3)

    assert pedido1.produtos[0][1] == 5

    assert len(pedido1.produtos) == 1

def test_calcular_total():
    mouse = Produto("Logitech A02", 80, 10)
    teclado = Produto("Razer pro 5", 150, 5)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(teclado, 1)

    assert pedido1.calcular_total() == Decimal("310")

def test_processar_pagamento():
    mouse = Produto("Logitech A02", 80, 10)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.processar_pagamento()

    assert mouse.estoque == 8

def test_processar_pagamento_estoque_insuficiente():
    mouse = Produto("Logitech A02", 80, 10)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 15)

    with pytest.raises(ValueError):
        pedido1.processar_pagamento()

    assert mouse.estoque == 10

def test_remover_produto():
    mouse = Produto("Logitech A02", 80, 10)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    pedido1.remover_produto(mouse)

    assert len(pedido1.produtos) == 0
    assert mouse.estoque == 10

def test_remover_produto_inexistente():
    mouse = Produto("Logitech A02", 80, 10)
    teclado = Produto("Razer pro 5", 150, 5)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    with pytest.raises(ValueError):
        pedido1.remover_produto(teclado)

    assert pedido1.produtos[0][0] is mouse

def test_processar_pagamento_estoque_insuficiente_multiplos_produtos():
    mouse = Produto("Logitech A02", 80, 10)
    teclado = Produto("Razer pro 5", 150, 5)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(teclado, 8)

    with pytest.raises(ValueError):
        pedido1.processar_pagamento()

    assert mouse.estoque == 10
    assert teclado.estoque == 5

def test_adicionar_produto_quantidade_zero():
    mouse = Produto("Logitech A02", 80, 10)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, 0)
    assert mouse.estoque == 10

def test_adicionar_produto_quantidade_decimal():
    mouse = Produto("Logitech A02", 80, 10)

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, 2.5)
    assert mouse.estoque == 10

def test_total_com_centavos():

    mouse = Produto("Logitech A02", 0.10, 10)
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 3)

    assert pedido1.calcular_total() == Decimal("0.30")