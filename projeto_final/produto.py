class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    @property
    def estoque(self):
        return self._estoque

    @estoque.setter
    def estoque(self, novo_estoque):
        if novo_estoque < 0:
            raise ValueError ("Estoque não pode ser negativo!")
        self._estoque = novo_estoque

    def adicionar_estoque(self, quantidade):
        if quantidade <= 0:
            raise ValueError ("Quantidade inválida!")
        self.estoque += quantidade

    def remover_estoque(self, quantidade):
        if quantidade <= 0 or self.estoque < quantidade:
            raise ValueError ("Quantidade/Estoque inválidos!")
        self.estoque -= quantidade