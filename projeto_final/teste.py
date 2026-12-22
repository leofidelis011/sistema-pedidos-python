
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido


def teste_adicionar_produto():
    mouse = Produto("Logitech A02", 80, 10)
    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")
    pedido1 = Pedido(cliente1)

    pedido1.adicionar_produto(mouse, 2)

    assert pedido1.produtos[0][1] == 2 
    assert pedido1.produtos[0][0] is mouse