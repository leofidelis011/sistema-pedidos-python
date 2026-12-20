from abc import ABC, abstractmethod

class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar_pagamento(self):
        pass

    def exibir_valor(self):
        print(f"Valor do pagamento: R${self.valor}")

    def aplicar_taxa(self, taxa):
        self.valor += self.valor * (taxa / 100)

class PagamentoPix(Pagamento):
    def __init__(self, valor, chave_pix):
        super().__init__(valor)
        self.chave_pix = chave_pix

    def processar_pagamento(self):
        print(
            "Modalidade: Pix\n"
            f"Chave utilizada: {self.chave_pix}")

class PagamentoCartao(Pagamento):
    def __init__(self, valor, numero_cartao):
        super().__init__(valor)
        self.numero_cartao = numero_cartao

    def processar_pagamento(self):
        print(
            "Modalidade: Cartão\n"
            f"Número do cartão: {self.numero_cartao}")

pix = PagamentoPix(5500, "username@gmail.com")
cartao = PagamentoCartao(8000, 123456789)

pix.exibir_valor()
cartao.exibir_valor()