import sqlite3

def conectar():
    return sqlite3.connect("database/database.db")

def criar_tabela():
    conexao = conectar()

    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT UNIQUE NOT NULL,
                preco REAL NOT NULL,
                categoria TEXT NOT NULL,
                estoque INTEGER DEFAULT 0 CHECK(estoque >= 0),
                created_at DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.commit()
    conexao.close()

def criar_produto(nome, preco, categoria, estoque):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("INSERT INTO produtos (nome, preco, categoria, estoque) VALUES (?, ?, ?, ?)", (nome, preco, categoria, estoque))

        conexao.commit()
        conexao.close()

def buscar_todos_produtos():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()

        conexao.close()

        return produtos

def buscar_por_categoria(categoria):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM produtos WHERE categoria = ?", (categoria,))
        produtos = cursor.fetchall()

        conexao.close()

        return produtos

def atualizar_estoque(id, estoque):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute("UPDATE produtos SET estoque = ? WHERE id = ?", (estoque, id))

        conexao.commit()
        conexao.close()