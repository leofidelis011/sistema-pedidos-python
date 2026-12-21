class Cliente:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def exibir_dados(self):
        print(
            f"Cliente: {self.nome}\n"
            f"Telefone: {self.telefone}\n"
            f"Email: {self.email}\n")

    def atualizar_dados(self, novo_nome, novo_telefone, novo_email):
        self.nome = novo_nome
        self.telefone = novo_telefone
        self.email = novo_email