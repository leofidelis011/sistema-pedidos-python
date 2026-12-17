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
        if novo_preco < 0:
            raise ValueError("Preço negativo!")

        self._preco = novo_preco

    @property
    def estoque(self):
        return self._estoque

    @estoque.setter
    def estoque(self, novo_estoque):
        if novo_estoque < 0:
            raise ValueError("Estoque negativo!")

        self._estoque = novo_estoque

    def adicionar_estoque(self, quantidade):
        if quantidade <= 0:
            print("Quantidade negativa ou zerada!")

        else:
            self.estoque += quantidade

    def remover_estoque(self, quantidade):
        if quantidade <= 0 or self.estoque < quantidade:
            print("Estoque negativo ou zerado!")

        else:
            self.estoque -= quantidade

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

# Criando produtos
mouse = Produto("Mouse", 80, 10)
teclado = Produto("Teclado", 150, 5)

# Criando pedido
pedido = Pedido("João")

# Adicionando os produtos
pedido.adicionar_produto(mouse, 2)
pedido.adicionar_produto(teclado, 1)

# Alterado o preço do mouse
mouse.preco = 100

# Alterando a quantidade do mouse
pedido.alterar_quantidade(mouse, 3)

# Removendo o teclado do pedido
pedido.remover_produto(teclado)

# Consultando o total do pedido e o estoque dos produtos
print(pedido.total)
print(mouse.estoque)
print(teclado.estoque)