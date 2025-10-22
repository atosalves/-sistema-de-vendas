import sqlite3

PRODUTOS_COM_ESTOQUE_MAIOR_QUE = "SELECT * FROM produtos WHERE estoque > ? ORDER BY categoria ASC, preco ASC"
BUSCAR_RELATORIO_VENDAS = "SELECT v.id, p.nome, p.categoria, v.data_venda FROM vendas v JOIN produtos p ON v.produto_id = p.id"
BUSCAR_VENDAS_RECEITAS_POR_CATEGORIA = """
        SELECT 
                p.categoria,
                COUNT(v.id),                    
                SUM(v.valor_total)
        FROM vendas v
        JOIN produtos p ON v.produto_id = p.id
        WHERE v.data_venda >= date('now', ?)
        GROUP BY p.categoria
"""
BUSCAR_PRODUTOS_MAIS_VENDIDOS = """
        SELECT 
                p.nome,
                p.categoria,
                SUM(v.quantidade) AS total_vendido
        FROM vendas v
        JOIN produtos p ON v.produto_id = p.id
        GROUP BY p.id
        ORDER BY total_vendido DESC
        LIMIT ?
"""
BUSCAR_PRODUTOS_NUNCA_VENDIDOS_OU_ESTOQUE_CRITICO = """
        SELECT 
                p.id,
                p.nome,
                p.categoria,
                p.estoque
        FROM produtos p
        LEFT JOIN vendas v ON p.id = v.produto_id
        WHERE v.id IS NULL OR p.estoque < 3
        GROUP BY p.id
        ORDER BY p.estoque ASC, p.nome ASC
"""


def conectar():
    return sqlite3.connect("database.db")


def buscar_produtos_com_estoque_maior_que(quantidade: int):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(PRODUTOS_COM_ESTOQUE_MAIOR_QUE, (quantidade,))
        produtos = cursor.fetchall()

        conexao.close()

        return produtos

def buscar_relatorio_vendas():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_RELATORIO_VENDAS)
        vendas = cursor.fetchall()

        conexao.close()

        return vendas

def buscar_vendas_receitas_por_categoria(range_dias: int):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_VENDAS_RECEITAS_POR_CATEGORIA, (f"-{range_dias} days",))
        vendas = cursor.fetchall()

        conexao.close()

        return vendas

def buscar_produtos_mais_vendidos(ate: int):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_PRODUTOS_MAIS_VENDIDOS, (ate,))
        vendas = cursor.fetchall()

        conexao.close()

        return vendas

def buscar_produtos_estoque_critico():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(BUSCAR_PRODUTOS_NUNCA_VENDIDOS_OU_ESTOQUE_CRITICO)
    produtos = cursor.fetchall()

    conexao.close()
    return produtos

for i in buscar_produtos_estoque_critico():
       print(i)
