class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def __str__(self):
        return f"Produto: {self.nome} | Preço: {self.preco:.2f} | Estoque: {self.estoque}"

mouse = Produto("Logitech A02", 80, 10)
notebook = Produto("Lenovo ThinkPad E14", 8295, 5)

produtos = [mouse, notebook]

for item in produtos:
    print(item)