
from decimal import Decimal, InvalidOperation

class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, novo_preco):
        try:
            novo_preco = Decimal(str(novo_preco))
        except InvalidOperation as erro:
            raise ValueError("Apenas números!") from erro
        if not novo_preco.is_finite():
            raise ValueError("O preço deve ser finito!")
        if novo_preco <= 0:
            raise ValueError("O preço deve ser maior que zero!")
        novo_preco_convertido = novo_preco.quantize(Decimal("0.01"))
        if novo_preco != novo_preco_convertido:
            raise ValueError("Valor excede a precisão máxima de 2 números decimais!")
        self._preco = novo_preco

    def _validar_estoque(self, valor):
        if type(valor) is not int:
            raise TypeError("Apenas valores inteiros!")

    @property
    def estoque(self):
        return self._estoque

    @estoque.setter
    def estoque(self, novo_estoque):
        self._validar_estoque(novo_estoque)
        if novo_estoque < 0:
            raise ValueError ("Estoque não pode ser negativo!")
        self._estoque = novo_estoque

    def adicionar_estoque(self, quantidade):
        self._validar_estoque(quantidade)
        if quantidade <= 0:
            raise ValueError ("Quantidade inválida!")
        self.estoque += quantidade

    def remover_estoque(self, quantidade):
        self._validar_estoque(quantidade)
        if quantidade <= 0 or self.estoque < quantidade:
            raise ValueError ("Quantidade/Estoque inválidos!")
        self.estoque -= quantidade