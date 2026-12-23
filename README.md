# Estudos de POO com Python

Este é um repositório de estudos, não um projeto pronto. Aqui pratico Python com foco em Programação Orientada a Objetos (POO), usando um sistema de pedidos como exemplo. O código evolui conforme avanço no aprendizado.

## Estrutura do projeto

```text
sistema-pedidos-python/
├── exercicios/                # exercícios práticos de POO
├── projeto_final/             # implementação do sistema de pedidos
│   ├── cliente.py
│   ├── pedido.py
│   └── produto.py
├── tests/                     # testes de cada classe e dos fluxos entre elas
│   ├── test_cliente.py
│   ├── test_integracao.py
│   ├── test_pedido.py
│   └── test_produto.py
├── .gitignore
└── README.md
```

## Conteúdos estudados

- Classes e objetos, construtores (`__init__`)
- Encapsulamento, properties e setters
- Composição entre classes
- Herança e classes abstratas
- Métodos especiais
- Validação de dados e exceções
- Testes automatizados com pytest
- Cobertura de testes (Statement Coverage e Branch Coverage)

## Funcionalidades implementadas

- Criação e atualização de dados de clientes
- Cadastro de produtos com validação de preço e estoque
- Adição e remoção de produtos em pedidos
- Atualização da quantidade de um produto já incluído no pedido
- Validação dos tipos e das quantidades informadas
- Cálculo do valor total do pedido
- Verificação de estoque antes de processar um pedido
- Baixa do estoque após a validação de todos os produtos do pedido

**Observação:** o método `processar_pagamento()` não realiza uma cobrança ou integração com serviço de pagamento. Ele verifica se há estoque suficiente para todos os itens e, se houver, efetua a baixa do estoque.

## Testes

Os testes unitários e de integração verificam o comportamento das classes `Cliente`, `Produto` e `Pedido`, incluindo validações, situações de erro e fluxos completos de pedidos.

## Tecnologias e ferramentas

- Python
- pytest
- pytest-cov
- Git e GitHub
- Visual Studio Code
- PostgreSQL (planejado para uma etapa futura)

## Como executar os testes

Na pasta raiz do repositório, instale as dependências:

```bash
python -m pip install pytest pytest-cov
```

Execute todos os testes:

```bash
python -m pytest
```

Para gerar o relatório de cobertura de instruções:

```bash
python -m pytest --cov=projeto_final --cov-report=term-missing
```

Para incluir a cobertura de decisões (branches):

```bash
python -m pytest --cov=projeto_final --cov-branch --cov-report=term-missing
```

## Próximos passos

- Implementar um CRUD
- Persistir os dados com PostgreSQL
- Ampliar as validações e o tratamento de erros
