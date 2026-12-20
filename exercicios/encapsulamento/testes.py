from exercicios.encapsulamento.produto import Produto
from exercicios.encapsulamento.pedido import Pedido

mouse = Produto("Mouse", 80, 10)
teclado = Produto("Teclado", 150, 5)
monitor = Produto("Monitor", 900, 3)

cliente = "João"

pedido = Pedido(cliente)

pedido.adicionar_produto(mouse, 2)
pedido.adicionar_produto(teclado, 1)
pedido.adicionar_produto(monitor, 2)

pedido.exibir_resumo()