import sqlite3

from produto import buscar_produto_por_id

def conectar():
    return sqlite3.connect("database/database.db")

def criar_tabela():
    conexao = conectar()

    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                valor_total REAL NOT NULL,
                quantidade INTEGER NOT NULL,
                data_venda DEFAULT CURRENT_TIMESTAMP,
                produto_id INTEGER NOT NULL,
                FOREIGN KEY (produto_id) REFERENCES produtos(id)
        )
    """)

    conexao.commit()
    conexao.close()

def criar_venda(produto_id, quantidade):
        conexao = conectar()
        cursor = conexao.cursor()

        preco = buscar_produto_por_id(produto_id)["preco"]
        valor_total = preco * quantidade

        cursor.execute("INSERT INTO vendas (valor_total, quantidade, produto_id) VALUES (?, ?, ?)", (valor_total, quantidade, produto_id))

        conexao.commit()
        conexao.close()

        
def buscar_todos_vendas():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM vendas")
        vendas = cursor.fetchall()

        conexao.close()

        return vendas

def buscar_vendas_entre(data_inicio, data_final):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM vendas WHERE data_venda BETWEEN ? AND ?", (data_inicio, data_final))
        produtos = cursor.fetchall()

        conexao.close()

        return produtos