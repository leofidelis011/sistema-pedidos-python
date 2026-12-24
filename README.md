# Estudos de POO com Python

Este repositório reúne exercícios e um projeto prático desenvolvidos durante meus estudos de Python, com foco em Programação Orientada a Objetos (POO), organização de código, validação de dados e testes automatizados.

O sistema de pedidos é um projeto didático para aplicar os conceitos estudados. Não é uma aplicação comercial nem está pronto para uso em produção. O código evolui conforme avanço nos estudos.

## Estrutura do projeto

```text
sistema-pedidos-python/
├── exercicios/                 # exercícios práticos de Python e POO
├── projeto_final/              # classes do sistema de pedidos
│   ├── cliente.py
│   ├── pedido.py
│   └── produto.py
├── tests/                      # testes unitários e de integração
│   ├── test_cliente.py
│   ├── test_integracao.py
│   ├── test_pedido.py
│   └── test_produto.py
├── .gitignore
└── README.md
```

## Conceitos estudados

- Classes, objetos e construtores (`__init__`)
- Encapsulamento com atributos, `@property` e setters
- Composição entre classes
- Herança e classes abstratas
- Métodos especiais
- Validação de dados e tratamento de exceções
- Precisão numérica com `Decimal` (diferença para `float`)
- Testes automatizados com `pytest`
- Parametrização de testes com `@pytest.mark.parametrize`
- Cobertura de testes: Statement Coverage e Branch Coverage

## Funcionalidades implementadas

- Criação e atualização de clientes
- Criação de produtos com validação de preço e estoque
- Adição de produtos a um pedido
- Soma das quantidades quando o mesmo produto é adicionado novamente ao pedido
- Remoção de produtos do pedido
- Validação do tipo de produto e da quantidade informada
- Cálculo do total do pedido utilizando `Decimal` para representar valores monetários
- Verificação da disponibilidade de estoque de todos os itens antes de realizar qualquer baixa
- Atualização do estoque após a validação dos itens do pedido

> **Observação:** o método `processar_pagamento()` não realiza uma cobrança nem se conecta a um serviço de pagamento. No estado atual do projeto, ele verifica se existe estoque suficiente para todos os itens e, se houver, realiza a baixa do estoque.

## Tecnologias e ferramentas

- Python
- `Decimal` (módulo padrão `decimal`)
- `pytest`
- `pytest-cov`
- Git e GitHub
- Visual Studio Code

## Como configurar o ambiente

Com o Python instalado, abra o terminal na pasta raiz do projeto e crie um ambiente virtual:

```powershell
python -m venv .venv
```

Ative o ambiente virtual no Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as ferramentas utilizadas nos testes:

```powershell
python -m pip install pytest pytest-cov
```

## Como executar os testes

Execute todos os testes a partir da pasta raiz do repositório:

```powershell
python -m pytest
```

Para gerar um relatório de cobertura de instruções:

```powershell
python -m pytest --cov=projeto_final --cov-report=term-missing
```

Para incluir a cobertura de branches:

```powershell
python -m pytest --cov=projeto_final --cov-branch --cov-report=term-missing
```

## Próximos passos

- Ampliar os cenários de testes e as validações
- Implementar operações CRUD
- Persistir os dados utilizando PostgreSQL
- Evoluir a organização e a arquitetura do projeto conforme avanço nos estudos
