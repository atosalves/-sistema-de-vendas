import sqlite3

from produto import ATUALIZAR_ESTOQUE, buscar_produto_por_id

CRIAR_TABELA = """
        CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                valor_total REAL NOT NULL,
                quantidade INTEGER NOT NULL,
                data_venda DEFAULT CURRENT_TIMESTAMP,
                produto_id INTEGER NOT NULL,
                FOREIGN KEY (produto_id) REFERENCES produtos(id)
        )
    """

CRIAR_VENDA = "INSERT INTO vendas (valor_total, quantidade, produto_id) VALUES (?, ?, ?)"
BUSCAR_TODOS_VENDAS = "SELECT * FROM vendas"
BUSCAR_VENDAS_ENTRE = "SELECT * FROM vendas WHERE data_venda BETWEEN ? AND ?"

def conectar():
    return sqlite3.connect("database/database.db")

def criar_tabela():
        conexao = conectar()

        cursor = conexao.cursor()
        cursor.execute(CRIAR_TABELA)

        conexao.commit()
        conexao.close()

def criar_venda(produto_id: int, quantidade: int):
        produto = buscar_produto_por_id(produto_id)
        estoque = produto["estoque"]

        if quantidade <= 0 or quantidade > estoque:
                print("quantidade inválida")
                return

        preco = produto["preco"]
        valor_total = preco * quantidade

        try:
                conexao = conectar()
                cursor = conexao.cursor()

                cursor.execute(CRIAR_VENDA, (valor_total, quantidade, produto_id))
                cursor.execute(ATUALIZAR_ESTOQUE, (estoque - quantidade, produto_id))

                conexao.commit() 
        except:
               print("não foi possível criar a venda")
        finally:
                conexao.close()
               


        
def buscar_todos_vendas():
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_TODOS_VENDAS)
        vendas = cursor.fetchall()

        conexao.close()

        return vendas

def buscar_vendas_entre(data_inicio, data_final):
        conexao = conectar()
        cursor = conexao.cursor()

        cursor.execute(BUSCAR_VENDAS_ENTRE, (data_inicio, data_final))
        vendas = cursor.fetchall()

        conexao.close()

        return vendas