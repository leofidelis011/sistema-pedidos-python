
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

mouse = Produto("Mouse", 80, 20)

cliente = Cliente("Felipe", "11999999999", "felipe@email.com")
pedido = Pedido(cliente)

try:
    pedido.adicionar_produto("Mouse", 2)
except TypeError as erro:
    print(erro)

try:
    pedido.adicionar_produto(mouse, 2)
except ValueError as erro:
    print(erro)

try:
    pedido.adicionar_produto(mouse, 2.5)
except ValueError as erro:
    print(erro)

try:
    pedido.adicionar_produto(mouse, True)
except ValueError as erro:
    print(erro)

print(pedido.produtos)