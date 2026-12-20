from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome):
        self.nome = nome

    def exibir_nome(self):
        print(f"Nome: {self.nome}")

    @abstractmethod
    def calcular_pagamento(self):
        pass

class FuncionarioCLT(Funcionario):
    def __init__(self, nome, salario_mensal):
        super().__init__(nome)
        self.salario_mensal = salario_mensal

    def calcular_pagamento(self):
        return f"Salário mensal: {self.salario_mensal}"

class FuncionarioPJ(Funcionario):
    def __init__(self, nome, valor_hora, horas_trabalhadas):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_pagamento(self):
        return f"Salário: {self.valor_hora * self.horas_trabalhadas}"

clt = FuncionarioCLT("João Neves", 3500)
pj = FuncionarioPJ("Lary Mendes", 80, 120)

funcionarios = [clt, pj]

for item in funcionarios:
    item.exibir_nome()
    print(item.calcular_pagamento())