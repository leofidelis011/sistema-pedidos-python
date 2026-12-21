from projeto_final.produto import Produto
from projeto_final.cliente import Cliente

cliente = Cliente("Felipe Augusto", "11997452038", "felipegustiv@mail")

cliente.exibir_dados()

cliente.atualizar_dados(novo_nome="Glauber Ferreira", novo_telefone="11409269573", novo_email="glauber269@mail")
cliente.exibir_dados()