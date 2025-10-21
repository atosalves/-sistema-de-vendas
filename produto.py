import sqlite3

CRIAR_TABELA = """
        CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT UNIQUE NOT NULL,
                preco REAL NOT NULL,
                categoria TEXT NOT NULL,
                estoque INTEGER NOT NULL,
                created_at DEFAULT CURRENT_TIMESTAMP
        )
    """
CRIAR_PRODUTO = "INSERT INTO produtos (nome, preco, categoria, estoque) VALUES (?, ?, ?, ?)"
BUSCAR_TODOS_PRODUTOS = "SELECT * FROM produtos"
BUSCAR_POR_CATEGORIA = "SELECT * FROM produtos WHERE categoria = ?"
ATUALIZAR_ESTOQUE = "UPDATE produtos SET estoque = ? WHERE id = ?"
BUSCAR_PRODUTO_POR_ID = "SELECT * FROM produtos WHERE id = ?"

def conectar():
    return sqlite3.connect("database.db")

def criar_tabela_produtos():
    conexao = conectar()

    cursor = conexao.cursor()
    cursor.execute(CRIAR_TABELA)

    conexao.commit()
    conexao.close()

def criar_produto(nome: str, preco: float, categoria: str, estoque: int):
        if not nome:
                print("nome inválido")
                return 
        if preco < 0:
                print("valor inválido")
                return
        if not categoria:
                print("categoria inválida")
                return 
        if estoque < 0:
                print("estoque inválido")
                return

        try:
                conexao = conectar()
                cursor = conexao.cursor()

                cursor.execute(CRIAR_PRODUTO, (nome, preco, categoria, estoque))
                id = cursor.lastrowid

                conexao.commit()
                conexao.close()

                print(f"produto criado com sucesso, id: {id}")
        except:
                print("não foi possível criar o produto")

def buscar_todos_produtos():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_TODOS_PRODUTOS)
        produtos = cursor.fetchall()

        conexao.close()

        return produtos

def buscar_por_categoria(categoria: str):
        if not categoria:
                print("categoria inválida")
                return

        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_POR_CATEGORIA, (categoria,))
        produtos = cursor.fetchall()

        conexao.close()

        return produtos



def atualizar_estoque(id: int, estoque: int):
        if estoque < 0:
                print("estoque inválido")
                return

        try:
                conexao = conectar()
                cursor = conexao.cursor()

                cursor.execute(ATUALIZAR_ESTOQUE, (estoque, id))

                conexao.commit()

                print("estoque do produto atualizado com sucesso")
        except:
                print("não foi possível atualizar o estoque do produto")
        finally:
                conexao.close()

def buscar_produto_por_id(id: int):
        conexao = conectar()
        conexao.row_factory = sqlite3.Row

        cursor = conexao.cursor()

        cursor.execute(BUSCAR_PRODUTO_POR_ID, (id,))
        produtos = cursor.fetchall()
                
        conexao.close()

        if len(produtos) == 0:
                print("produto não encontrado")
                return

        return produtos[0]
