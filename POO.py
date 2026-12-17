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
        self._total = 0

    @property
    def total(self):
        return self._total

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

                if diferenca < 0:
                    produto.estoque += abs(diferenca)
                    self._produtos[indice] = (item[0], nova_quantidade, item[2])
                    
            indice += 1

        if not encontrado:
            print("Produto não encontrado!")

    def calcular_total(self):
        self._total = 0

        for item in self._produtos:
            res = item[2] * item[1]
            self._total += res
        return self._total

# Criando produtos
mouse = Produto("Mouse", 80, 10)
teclado = Produto("Teclado", 150, 5)

# Criando pedido
pedido = Pedido("João")

# 1. Adicionando produtos
pedido.adicionar_produto(mouse, 3)
pedido.adicionar_produto(teclado, 2)

print("\n--- TESTE 1: ADIÇÃO ---")
print("Estoque do mouse:", mouse.estoque)       # Esperado: 7
print("Estoque do teclado:", teclado.estoque)   # Esperado: 3

# 2. Adicionando mais unidades do mesmo produto
pedido.adicionar_produto(mouse, 2)

print("\n--- TESTE 2: ADIÇÃO DO MESMO PRODUTO ---")
print("Quantidade de produtos no pedido:", len(pedido._produtos))  # Esperado: 2
print("Quantidade de mouse:", pedido._produtos[0][1])               # Esperado: 5

# 3. Alterando quantidade
pedido.alterar_quantidade(mouse, 4)

print("\n--- TESTE 3: ALTERAÇÃO ---")
print("Quantidade de mouse:", pedido._produtos[0][1])  # Esperado: 4
print("Estoque do mouse:", mouse.estoque)                # Esperado: 6

# 4. Removendo produto
pedido.remover_produto(teclado)

print("\n--- TESTE 4: REMOÇÃO ---")
print("Estoque do teclado:", teclado.estoque)  # Esperado: 5
print("Produtos no pedido:", len(pedido._produtos))  # Esperado: 1

# 5. Testando preço histórico
mouse.preco = 100

print("\n--- TESTE 5: PREÇO HISTÓRICO ---")
print("Preço atual do mouse:", mouse.preco)  # Esperado: 100
print("Preço registrado no pedido:", pedido._produtos[0][2])  # Esperado: 80

# 6. Calculando total
print("\n--- TESTE 6: TOTAL ---")
print("Total do pedido:", pedido.calcular_total())  # Esperado: 320

# 7. Testando validações
print("\n--- TESTE 7: VALIDAÇÕES ---")

try:
    pedido.adicionar_produto(mouse, 0)
except ValueError as erro:
    print("Adição inválida capturada:", erro)

try:
    pedido.alterar_quantidade(mouse, -2)
except ValueError as erro:
    print("Alteração inválida capturada:", erro)

try:
    pedido.adicionar_produto(mouse, 100)
except ValueError as erro:
    print("Estoque insuficiente capturado:", erro)