
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente
from projeto_final.pedido import Pedido

mouse = Produto("Logitech A02", 80, 20)
notebook = Produto("ThinkPad E14", 8260, 5)

cliente1 = Cliente("Felipe Augusto", "11997452038", "felipegustiv@mail")

pedido1 = Pedido(cliente1)

pedido1.adicionar_produto(mouse, 2)
pedido1.adicionar_produto(notebook, 1)

pedido1.processar_pagamento()

print(f"Estoque do mouse: {mouse.estoque}")
print(f"Estoque do notebook: {notebook.estoque}")