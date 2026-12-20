from exercicios.encapsulamento.produto import Produto

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._produtos = []

    @property
    def total(self):
        total = 0

        for item in self._produtos:
            res = item[1] * item[2]
            total += res
        return total

    def adicionar_produto(self, produto, quantidade):
        encontrado = False
        indice = 0
        preco_unitario = produto.preco

        if quantidade <= 0 or produto.estoque < quantidade:
            raise ValueError("Quantidade/Estoque insuficiente!")
        for item in self._produtos:
            if produto == item[0]:
                encontrado = True
                self._produtos[indice] = (item[0], item[1] + quantidade, item[2])
            indice += 1

        produto.estoque -= quantidade

        if not encontrado:
            self._produtos.append((produto, quantidade, preco_unitario))
            
    def remover_produto(self, produto):
        encontrado = False

        for item in self._produtos:
            if produto == item[0]:
                encontrado = True
                self._produtos.remove(item)
                produto.estoque += item[1]
                break

        if not encontrado:
            print("Produto não encontrado!")

    def alterar_quantidade(self, produto, nova_quantidade):
        encontrado = False
        indice = 0

        if nova_quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero!")
        
        for item in self._produtos:
            if produto == item[0]:
                encontrado = True
                quantidade_antiga = item[1]
                diferenca = nova_quantidade - quantidade_antiga

                if diferenca > 0:
                    if produto.estoque < diferenca:
                        raise ValueError("Estoque insuficiente!")
                    else:
                        produto.estoque -= diferenca
                        self._produtos[indice] = (item[0], nova_quantidade, item[2])

                elif diferenca < 0:
                    produto.estoque += abs(diferenca)
                    self._produtos[indice] = (item[0], nova_quantidade, item[2])
                    
            indice += 1

        if not encontrado:
            print("Produto não encontrado!")

    def exibir_resumo(self):
        print(f"===== RESUMO DO PEDIDO =====\nCliente: {self.cliente}\n")
        for item in self._produtos:
            subtotal = item[1] * item[2]
            print(
                f"Produto: {item[0].nome}\nQuantidade: {item[1]}\nPreço unitário: R${item[2]:.2f}\n"
                f"Subtotal: R${subtotal:.2f}\n")
        print(f"Total do pedido: R${self.total:.2f}")