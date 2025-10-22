# Desafio Técnico — Sistema simples de produtos e vendas

Projeto pequeno em Python (SQLite) criado como teste técnico para vaga de estágio.  
Objetivo: CRUD básico de produtos, registro de vendas e algumas consultas/relatórios.

## Estrutura

- produto.py — criação/consulta/atualização de produtos (contém queries SQL).
- venda.py — criação/consulta de vendas (contém queries SQL).
- produto_venda.py — queries e funções auxiliares para relatórios e buscas compostas.
- popular.py — popula o banco com dados fictícios e cria vendas aleatórias.
- main.py — interface de terminal (menu) para usar as funcionalidades.

## Requisitos

- Python 3.8+ (apenas stdlib: sqlite3, random)

## Banco de dados

O arquivo de banco usado é `database.db` (no diretório do projeto). As funções já criam as tabelas se não existirem:

- produtos
- vendas

## Como executar (Windows)

1. Criar e ativar ambiente virtual (opcional, recomendado)

   - python -m venv venv
   - venv\Scripts\activate

2. Rodar o script principal (menu)

   - python main.py

3. Popular com dados de exemplo

   - python popular.py

4. Inspecionar o banco
   - Com DB Browser for SQLite: abrir `database.db`
   - Com CLI:
     - sqlite3 database.db
     - .tables
     - SELECT \* FROM produtos LIMIT 10;

## Uso rápido das funcionalidades

- Criar produto: menu opção 1
- Listar produtos: opção 2
- Buscar por categoria: opção 3
- Atualizar estoque: opção 4
- Criar venda: opção 5 (informa ID do produto e quantidade)
- Listar vendas: opção 6
- Buscar vendas por período: opção 7 (datas no formato `YYYY-MM-DD`)
- Relatórios e buscas especiais: opções 8–11

## Observações

- Validações simples estão em `produto.py` e `venda.py` (ex.: estoque/quantidade).
- `produto_venda.py` centraliza queries mais complexas (relatórios).
- `popular.py` gera vendas aleatórias — algumas tentativas podem falhar se a quantidade exceder o estoque disponível.
