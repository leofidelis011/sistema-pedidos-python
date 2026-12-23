
from projeto_final.cliente import Cliente

def test_criar_cliente():

    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")

    assert cliente1.nome == "André Mendes"
    assert cliente1.telefone == "11999999999"
    assert cliente1.email == "andrm3ndes@mail"

def test_atualizar_dados():

    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")

    cliente1.atualizar_dados("Felipe Augusto", "118473602936", "filipgust@mail")

    assert cliente1.nome == "Felipe Augusto"
    assert cliente1.telefone == "118473602936"
    assert cliente1.email == "filipgust@mail"

def test_exibir_dados(capsys):

    cliente1 = Cliente("André Mendes", "11999999999", "andrm3ndes@mail")

    cliente1.exibir_dados()
    captura = capsys.readouterr()

    assert "André Mendes" in captura.out
    assert "11999999999" in captura.out
    assert "andrm3ndes@mail" in captura.out