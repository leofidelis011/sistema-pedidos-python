
from decimal import Decimal
import pytest
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

def test_fluxo_completo_pedido(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")

    pedido1 = Pedido(cliente1)
    pedido1.adicionar_produto(mouse, 2)

    assert pedido1.calcular_total() == Decimal("160")

    pedido1.processar_pagamento()

    assert pedido1.cliente is cliente1
    assert mouse.estoque == 8

def test_fluxo_completo_multiplos_produtos(mouse, teclado):
    cliente = Cliente("Makarov", "119934782096", "makrvs@mail.com")

    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 2)
    pedido.adicionar_produto(teclado, 1)

    assert pedido.calcular_total() == Decimal("310")

    pedido.processar_pagamento()

    assert mouse.estoque == 8
    assert teclado.estoque == 4

def test_fluxo_completo_estoque_insuficiente(mouse, teclado):
    cliente = Cliente("Makarov", "119934782096", "makrvs@mail.com")

    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 2)
    pedido.adicionar_produto(teclado, 8)

    with pytest.raises(ValueError):
        pedido.processar_pagamento()

    assert mouse.estoque == 10
    assert teclado.estoque == 5