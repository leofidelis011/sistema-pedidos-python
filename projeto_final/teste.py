
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

mouse = Produto("Mouse", 80, 20)

cliente = Cliente("Felipe", "11999999999", "felipe@email.com")
pedido = Pedido(cliente)

pedido.adicionar_produto(mouse, 3)
pedido.remover_produto(mouse)

print(mouse.estoque)
print(pedido.produtos)