import sqlite3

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

