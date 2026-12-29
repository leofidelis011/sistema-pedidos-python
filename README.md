# Sistema de Pedidos em Python

Projeto desenvolvido durante meus estudos de Python e Programação Orientada a Objetos (POO), com o objetivo de construir gradualmente um sistema de gerenciamento de pedidos.

O projeto é utilizado para praticar conceitos de programação, organização de código, regras de negócio, validação de dados e testes automatizados.

**Status:** em desenvolvimento.

> Este é um projeto educacional. Não é uma aplicação comercial nem está pronto para uso em produção.

## Funcionalidades implementadas

### Clientes

- Criação de clientes.
- Validação de objetos utilizados na criação de pedidos.

### Produtos

- Cadastro de produtos com validação de preço e estoque.
- Controle de estoque.
- Adição e remoção de unidades.
- Validação de tipos e valores.
- Utilização de `Decimal` para representar valores monetários.

### Pedidos

- Criação de pedidos associados a clientes.
- Adição e remoção de produtos.
- Soma de quantidades quando um produto já existe no pedido.
- Cálculo do valor total.
- Controle de estado do pedido (`pendente` e `pago`).
- Bloqueio de alterações em pedidos já pagos.
- Verificação de estoque antes do processamento.
- Rollback do estoque em caso de falha durante o processamento.
- Congelamento dos preços no momento da confirmação do pagamento.

> O método `processar_pagamento()` não realiza uma cobrança financeira. Atualmente, ele valida a disponibilidade de estoque, efetua a baixa e altera o estado do pedido.

## Tecnologias e ferramentas

- Python
- Programação Orientada a Objetos (POO)
- `Decimal`
- `pytest`
- `pytest-cov`
- Git e GitHub
- Visual Studio Code

## Estrutura do projeto

```text
sistema-pedidos-python/
├── exercicios/
├── projeto_final/
│   ├── cliente.py
│   ├── pedido.py
│   └── produto.py
├── tests/
│   ├── conftest.py
│   ├── test_cliente.py
│   ├── test_integracao.py
│   ├── test_pedido.py
│   └── test_produto.py
├── .gitignore
└── README.md
```

## Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/leofidelis011/sistema-pedidos-python.git
```

Entre na pasta:

```bash
cd sistema-pedidos-python
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as ferramentas de teste:

```bash
python -m pip install pytest pytest-cov
```

## Executando os testes

Para executar toda a suíte:

```bash
python -m pytest
```

Para verificar a cobertura de código:

```bash
python -m pytest --cov=projeto_final --cov-report=term-missing
```

Para incluir a cobertura de branches:

```bash
python -m pytest --cov=projeto_final --cov-branch --cov-report=term-missing
```

## Conceitos praticados

- Classes, objetos e construtores.
- Encapsulamento com `@property` e setters.
- Composição entre objetos.
- Herança e classes abstratas.
- Métodos especiais.
- Validação de dados e tratamento de exceções.
- Precisão monetária com `Decimal`.
- Regras de negócio.
- Gerenciamento de estado.
- Tratamento de falhas e rollback.
- Testes unitários e de integração.
- Testes parametrizados com `pytest.mark.parametrize`.

## Próximos passos

O projeto continuará evoluindo para se aproximar de uma aplicação backend real.

- [X] Revisar e consolidar os testes de estoque.
- [ ] Implementar persistência com PostgreSQL.
- [ ] Integrar Python ao banco de dados utilizando `psycopg`.
- [ ] Trabalhar com relacionamentos e transações SQL.
- [ ] Desenvolver uma API REST utilizando FastAPI.
- [ ] Implementar validações e tratamento de requisições HTTP.
- [ ] Estudar autenticação e autorização.
- [ ] Containerizar a aplicação com Docker.

---

Projeto de estudos desenvolvido por [leofidelis011](https://github.com/leofidelis011).
