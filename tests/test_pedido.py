
from unittest.mock import patch
from decimal import Decimal
import pytest
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

def test_adicionar_produto(mouse):

    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    assert pedido1.produtos[0][1] == 2
    assert pedido1.produtos[0][0] is mouse

def test_adicionar_produto_quantidade_invalida(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)
    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, -2)

def test_adicionar_produto_tipo_invalido():
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)
    with pytest.raises(TypeError):
        pedido1.adicionar_produto("Mouse", 2)

def test_adicionar_produto_existente(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(mouse, 3)

    assert pedido1.produtos[0][1] == 5

    assert len(pedido1.produtos) == 1

def test_calcular_total(mouse, teclado):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(teclado, 1)

    assert pedido1.calcular_total() == Decimal("310")

def test_processar_pagamento(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.processar_pagamento()

    assert mouse.estoque == 8

def test_processar_pagamento_estoque_insuficiente(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 15)

    with pytest.raises(ValueError):
        pedido1.processar_pagamento()

    assert mouse.estoque == 10
    assert pedido1.status == "pendente"

def test_remover_produto(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    pedido1.remover_produto(mouse)

    assert len(pedido1.produtos) == 0
    assert mouse.estoque == 10

def test_remover_produto_inexistente(mouse, teclado):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    with pytest.raises(ValueError):
        pedido1.remover_produto(teclado)

    assert pedido1.produtos[0][0] is mouse

def test_processar_pagamento_estoque_insuficiente_multiplos_produtos(mouse, teclado):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)
    pedido1.adicionar_produto(teclado, 8)

    with pytest.raises(ValueError):
        pedido1.processar_pagamento()

    assert mouse.estoque == 10
    assert teclado.estoque == 5

def test_adicionar_produto_quantidade_zero(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, 0)
    assert mouse.estoque == 10

def test_adicionar_produto_quantidade_decimal(mouse):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    with pytest.raises(ValueError):
        pedido1.adicionar_produto(mouse, 2.5)
    assert mouse.estoque == 10

def test_total_com_centavos(mouse):

    mouse.preco = Decimal("0.10")
    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 3)

    assert pedido1.calcular_total() == Decimal("0.30")

def test_calcular_total_com_multiplos_produtos_e_centavos(mouse, teclado, cabo):

    cliente1 = Cliente("Manuela Bianchi", "11999934599", "manub1anchs@mail")
    pedido1 = Pedido(cliente1)

    mouse.preco = Decimal("0.10")
    teclado.preco = Decimal("0.20")
    cabo.preco = Decimal("0.30")

    pedido1.adicionar_produto(mouse, 1)
    pedido1.adicionar_produto(teclado, 1)
    pedido1.adicionar_produto(cabo, 1)

    assert pedido1.calcular_total() == Decimal("0.60")

def test_pedido_criado(mouse):

    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    assert pedido.status == "pendente"

    pedido.adicionar_produto(mouse, 2)

    assert pedido.status == "pendente"

def test_pagamento_concluido(mouse):
    
    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 2)

    pedido.processar_pagamento()

    assert pedido.status == "pago"
    assert mouse.estoque == 8

def test_pagamento_duplicado(teclado):

    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    pedido.adicionar_produto(teclado, 2)

    pedido.processar_pagamento()

    assert pedido.status == "pago"
    assert teclado.estoque == 3

    with pytest.raises(ValueError):
        pedido.processar_pagamento()

    assert pedido.status == "pago"
    assert teclado.estoque == 3

def test_rollback_pagamento(teclado, monitor, mouse):

    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    pedido.adicionar_produto(teclado, 1)
    pedido.adicionar_produto(monitor, 1)
    pedido.adicionar_produto(mouse, 1)

    with patch.object(monitor, "remover_estoque", side_effect=RuntimeError("falha inesperada")):
        with pytest.raises(RuntimeError):
            pedido.processar_pagamento()

        assert teclado.estoque == 5
        assert monitor.estoque == 8
        assert mouse.estoque == 10
        assert pedido.status == "pendente"
        assert all(item[2] is None for item in pedido.produtos)

def test_adicionar_produto_pedido_pago(mouse, teclado):
    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 1)
    pedido.processar_pagamento()
    with pytest.raises(ValueError):
        pedido.adicionar_produto(teclado, 2)

    assert len(pedido.produtos) == 1
    assert pedido.produtos[0][0] is mouse
    assert pedido.produtos[0][1] == 1
    assert pedido.status == "pago"

def test_processar_pagamento_pedido_vazio():
    cliente = Cliente("Leonardo", "12345678900", "leo@email.com")
    pedido = Pedido(cliente)

    with pytest.raises(ValueError):
        pedido.processar_pagamento()

    assert pedido.status == "pendente"

def test_criar_pedido_cliente_invalido():
    with pytest.raises(TypeError):
        Pedido("Fidelis")

def test_remover_produto_pedido_pago(mouse):
    cliente = Cliente("Tim Maia", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)

    pedido.adicionar_produto(mouse, 1)
    pedido.processar_pagamento()
    with pytest.raises(ValueError):
        pedido.remover_produto(mouse)
    assert pedido.produtos[0][0] is mouse
    assert pedido.produtos[0][1] == 1
    assert pedido.status == "pago"

def test_pedido_pendente(mouse):
    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)
    mouse.preco = 100
    pedido.adicionar_produto(mouse, 1)
    mouse.preco = 120
    assert pedido.calcular_total() == 120
    assert pedido.produtos[0][2] is None

def test_pedido_pago(mouse):
    cliente = Cliente("Fidelis", "11032780389", "leoVI123@mail.com")
    pedido = Pedido(cliente)
    mouse.preco = 100
    pedido.adicionar_produto(mouse, 1)
    pedido.processar_pagamento()
    mouse.preco = 120
    assert pedido.calcular_total() == 100
    assert pedido.produtos[0][2] == Decimal("100")