from projeto_final.projeto import Produto

produto = Produto("Mouse Logitech", 80, 10)

try:
    produto.adicionar_estoque(0)
except ValueError as erro:
    print(erro)

try:
    produto.remover_estoque(20)
except ValueError as erro:
    print(erro)