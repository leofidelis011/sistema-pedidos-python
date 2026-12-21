from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

cliente1 = Cliente("Felipe Augusto", "11997452038", "felipegustiv@mail")

pedido1 = Pedido(cliente1)

print(pedido1.cliente)
print(pedido1.produtos)
