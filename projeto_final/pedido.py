
from decimal import Decimal
from projeto_final.produto import Produto
from projeto_final.cliente import Cliente

class Pedido:
    def __init__(self, cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("Cliente precisa ser um objeto da classe Cliente!")
        self.cliente = cliente
        self.produtos = []
        self.status = "pendente"

    def adicionar_produto(self, produto, quantidade):
        self._validar_pedido_pendente()
        encontrado = False

        if not isinstance(produto, Produto):
            raise TypeError("O produto precisa ser um objeto da classe Produto!")

        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantidade inválida!")        
            
        for item in self.produtos:
            if produto is item[0]:
                encontrado = True
                item[1] += quantidade
                break

        if not encontrado:
            self.produtos.append([produto, quantidade, None])

    def calcular_total(self):
        total = Decimal("0")

        for item in self.produtos:
            if self.status == "pendente":
                preco = item[0].preco
            else:
                preco = item[2] 

            subtotal = preco * item[1]
            total += subtotal              

        return total

    def processar_pagamento(self):
        baixa = []

        if self.status == "pago":
            raise ValueError("Esse pedido já foi pago")
        if len(self.produtos) == 0:
            raise ValueError("O pedido está vazio!")
        for item in self.produtos:
            if item[0].estoque < item[1]:
                raise ValueError("Estoque insuficiente!")
        try:
            for item in self.produtos:
                item[0].remover_estoque(item[1])
                baixa.append((item[0], item[1]))
        except Exception:
            for item in baixa:
                item[0].adicionar_estoque(item[1])
            raise
        for item in self.produtos:
            item[2] = item[0].preco
        self.status = "pago"

    def remover_produto(self, produto):
        self._validar_pedido_pendente()
        encontrado = False

        for item in self.produtos:
            if produto is item[0]:
                encontrado = True
                self.produtos.remove(item)
                break

        if not encontrado:
            raise ValueError("Produto não encontrado")

    def _validar_pedido_pendente(self):
        if self.status == "pendente":
            return
        raise ValueError("Você não pode adicionar um produto em um pedido já pago!")