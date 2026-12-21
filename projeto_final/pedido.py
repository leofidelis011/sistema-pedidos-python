class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente 
        self.produtos = []

    def adicionar_produto(self, produto, quantidade):
        self.produtos.append([produto, quantidade])