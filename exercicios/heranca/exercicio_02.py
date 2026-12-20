#Pequeno sistema de funcionários

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def exibir_dados(self):
        print(
            f"Nome: {self.nome}\n"
            f"Salário: {self.salario}")

class Gerente(Funcionario):
    def __init__(self, nome, salario, departamento):
        super().__init__(nome, salario)
        self.departamento = departamento

    def exibir_dados(self):
        super().exibir_dados()
        print(f"Departamento: {self.departamento}")

class Pagamento:
    def __init__(self, valor):
        self.valor = valor

    def processar_pagamento(self):
        print(f"Iniciando processamento do pagamento de R${self.valor}...")

class PagamentoCartao(Pagamento):
    def __init__(self, valor, numero_cartao):
        super().__init__(valor)
        self.numero_cartao = numero_cartao

    def processar_pagamento(self):
        super().processar_pagamento()
        print(
            "Modalidade: Cartão\n"
            f"Número do cartão: {self.numero_cartao}")

class PagamentoPix(Pagamento):
    def __init__(self, valor, chave_pix):
        super().__init__(valor)
        self.chave_pix = chave_pix

    def processar_pagamento(self):
        super().processar_pagamento()
        print(
            "Modalidade: Pix\n"
            f"Chave utilizada: {self.chave_pix}")

pagamento = Pagamento(8000)
cartao = PagamentoCartao(8000, 1234567890123456)
pix = PagamentoPix(8000, "usuario@email.com")

pagamento.processar_pagamento()
cartao.processar_pagamento()
pix.processar_pagamento()