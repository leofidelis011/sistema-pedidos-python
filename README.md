# Sistema de pedidos em Python

Este repositório é um projeto de estudos desenvolvido para praticar **Programação Orientada a Objetos (POO) com Python**. O sistema de pedidos é um exemplo prático para aplicar os conceitos aprendidos; não é uma aplicação pronta para uso em produção.

## Funcionalidades implementadas

### Cliente
- Criação de objetos `Cliente` com nome, telefone e e-mail.
- Exibição dos dados do cliente.
- Atualização dos dados cadastrais.

### Produto
- Cadastro de produtos com nome, preço e estoque.
- Validação para impedir preços iguais ou menores que zero.
- Validação para impedir estoque negativo.
- Adição e remoção de unidades do estoque, com validação das quantidades.

### Pedido
- Associação de um pedido a um cliente.
- Adição e remoção de produtos.
- Soma das quantidades quando o mesmo produto é adicionado novamente.
- Validação do tipo do produto e da quantidade informada.
- Cálculo do valor total do pedido.
- Verificação do estoque antes de realizar a baixa das quantidades.

> **Observação:** o método `processar_pagamento()` ainda não realiza uma cobrança ou integração com um serviço de pagamento. Atualmente, ele verifica se há estoque suficiente para todos os itens e, se houver, dá baixa nas quantidades.

## Estrutura do projeto

```text
sistema-pedidos-python/
├── exercicios/             # Exercícios práticos de POO
├── projeto_final/
│   ├── cliente.py          # Classe Cliente
│   ├── pedido.py           # Classe Pedido
│   ├── produto.py          # Classe Produto
│   └── teste.py
├── tests/
│   ├── test_cliente.py     # Testes da classe Cliente
│   ├── test_pedido.py      # Testes da classe Pedido
│   ├── test_produto.py     # Testes da classe Produto
│   └── test_integracao.py  # Testes dos fluxos entre as classes
├── .gitignore
└── README.md
```

## Conceitos e ferramentas praticados

- Classes, objetos e construtores (`__init__`).
- Encapsulamento com `@property` e setters.
- Composição entre objetos.
- Validação de dados e tratamento de exceções.
- Manipulação de listas e objetos.
- Testes automatizados com **pytest**: testes unitários e de integração.
- Controle de versão com **Git e GitHub**.

## Testes automatizados

O projeto possui **29 testes automatizados**, todos passando na última execução local:

| Arquivo | Quantidade |
|---|---:|
| `test_cliente.py` | 3 |
| `test_produto.py` | 11 |
| `test_pedido.py` | 12 |
| `test_integracao.py` | 3 |
| **Total** | **29** |

Os testes verificam tanto os comportamentos esperados quanto situações inválidas, como quantidades incorretas e estoque insuficiente.

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/leofidelis011/sistema-pedidos-python.git
cd sistema-pedidos-python
```

### 2. Crie e ative um ambiente virtual

No Windows, usando PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No Windows, usando Prompt de Comando:

```bat
.venv\Scripts\activate.bat
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale o pytest

```bash
python -m pip install pytest
```

### 4. Execute os testes

Na pasta raiz do projeto, rode:

```bash
python -m pytest
```

## Próximos passos

Este projeto continua em desenvolvimento como parte dos meus estudos. Entre as possíveis próximas etapas estão ampliar as funcionalidades do sistema e estudar a persistência dos dados com PostgreSQL. Esses itens ainda não fazem parte da implementação atual.
