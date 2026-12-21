class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente 
        self.produtos = []

    def adicionar_produto(self, produto, quantidade):
        self.produtos.append([produto, quantidade])

    def calcular_total(self):
        total = 0

        for item in self.produtos:
            subtotal = item[0].preco * item[1]
            total += subtotal

        return f"Total: R${total:.2f}"