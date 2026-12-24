
from decimal import Decimal
import pytest
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido
from projeto_final.produto import Produto

def test_fluxo_completo_pedido():
    
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")

    mouse = Produto("Logitech A02", 80, 10)

    pedido1 = Pedido(cliente1)
    pedido1.adicionar_produto(mouse, 2)

    assert pedido1.calcular_total() == Decimal("160")

    pedido1.processar_pagamento()

    assert pedido1.cliente is cliente1
    assert mouse.estoque == 8

def test_fluxo_completo_multiplos_produtos():
    cliente = Cliente("Makarov", "119934782096", "makrvs@mail.com")

    mouse = Produto("Logitech A02", 80, 10)
    teclado = Produto("Shark X82 HE", 150, 5)

    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 2)
    pedido.adicionar_produto(teclado, 1)

    assert pedido.calcular_total() == Decimal("310")

    pedido.processar_pagamento()

    assert mouse.estoque == 8
    assert teclado.estoque == 4

def test_fluxo_completo_estoque_insuficiente():
    cliente = Cliente("Makarov", "119934782096", "makrvs@mail.com")

    mouse = Produto("Logitech A02", 80, 10)
    teclado = Produto("Shark X82 HE", 150, 5)

    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 2)
    pedido.adicionar_produto(teclado, 8)

    with pytest.raises(ValueError):
        pedido.processar_pagamento()

    assert mouse.estoque == 10
    assert teclado.estoque == 5