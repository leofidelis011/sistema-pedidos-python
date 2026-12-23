# Estudos de POO com Python

Este é um repositório de **estudos**, não um projeto pronto. Aqui pratico Python com foco em Programação Orientada a Objetos (POO), e o código evolui conforme avanço no aprendizado.

## Estrutura

- `exercicios/`: exercícios por assunto (encapsulamento, herança, classes abstratas, métodos especiais)
- `projeto_final/`: sistema de pedidos (clientes, produtos, estoque e pedidos), que reúne o que aprendi
- `tests/`: testes automatizados do projeto final, com pytest

## Conteúdos estudados

- Classes e objetos, construtores (`__init__`)
- Encapsulamento, properties e setters
- Composição entre classes
- Herança
- Classes abstratas
- Métodos especiais (`__str__`)
- Validação de dados e exceções
- Testes unitários com pytest
- Testes de integração (em andamento)

## Objetivo do projeto final

Desenvolver um sistema de pedidos em Python para praticar os conceitos de Programação Orientada a Objetos, organização de módulos, validação de dados e manipulação de estoque.

## Status do projeto final

- [x] Classes `Cliente`, `Produto` e `Pedido`
- [x] Adição, atualização de quantidade e remoção de produtos no pedido
- [x] Validação de tipo e quantidade dos produtos do pedido
- [x] Validação de preço e estoque do produto
- [x] Cálculo do total do pedido
- [x] Processamento do pedido com baixa de estoque
- [x] Testes unitários das classes `Produto`, `Cliente` e `Pedido`
- [ ] Testes de integração (em andamento)
- [ ] CRUD
- [ ] Integração com banco de dados (PostgreSQL)
- [ ] Mais validações e tratamento de erros

## Tecnologias e ferramentas

- Python
- pytest
- Git e GitHub
- VS Code
- PostgreSQL (planejado)

## Como executar os testes

Instale o pytest e, na pasta raiz do repositório, rode:

    pip install pytest
    python -m pytest