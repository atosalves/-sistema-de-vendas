import random
from produto import criar_tabela_produtos, criar_produto, buscar_todos_produtos
from venda import criar_tabela_vendas, criar_venda

criar_tabela_produtos()
criar_tabela_vendas()


produtos_ficticios = [
    {"nome": "Caneta Azul", "preco": 3.50, "categoria": "Papelaria", "estoque": 20},
    {"nome": "Caderno 100 folhas", "preco": 12.00, "categoria": "Papelaria", "estoque": 15},
    {"nome": "Lápis HB", "preco": 2.00, "categoria": "Papelaria", "estoque": 25},
    {"nome": "Borracha Macia", "preco": 1.50, "categoria": "Papelaria", "estoque": 30},
    {"nome": "Mochila Escolar", "preco": 80.00, "categoria": "Bolsas", "estoque": 10},
    {"nome": "Garrafa Térmica", "preco": 50.00, "categoria": "Cozinha", "estoque": 8},
    {"nome": "Camiseta Algodão", "preco": 35.00, "categoria": "Roupas", "estoque": 12},
    {"nome": "Tênis Esportivo", "preco": 120.00, "categoria": "Calçados", "estoque": 5},
    {"nome": "Mouse Gamer", "preco": 150.00, "categoria": "Eletrônicos", "estoque": 7},
    {"nome": "Teclado Mecânico", "preco": 250.00, "categoria": "Eletrônicos", "estoque": 6},
    {"nome": "Monitor LED", "preco": 700.00, "categoria": "Eletrônicos", "estoque": 3},
    {"nome": "Cadeira de Escritório", "preco": 350.00, "categoria": "Móveis", "estoque": 4},
    {"nome": "Mesa de Madeira", "preco": 500.00, "categoria": "Móveis", "estoque": 0},
    {"nome": "Livro de Python", "preco": 60.00, "categoria": "Livros", "estoque": 10},
    {"nome": "Fone de Ouvido", "preco": 200.00, "categoria": "Eletrônicos", "estoque": 8}
]

for p in produtos_ficticios:
    criar_produto(p["nome"], p["preco"], p["categoria"], p["estoque"])

from produto import buscar_todos_produtos
produtos = buscar_todos_produtos()

for _ in range(15):
    produto = random.choice(produtos)
    produto_id = produto[0]
    estoque_disponivel = produto[4]

    quantidade = random.randint(1, 10)
    criar_venda(produto_id, quantidade)

print("banco populado")