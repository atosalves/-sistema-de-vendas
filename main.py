from produto import (
    criar_tabela_produtos, criar_produto, buscar_todos_produtos,
    buscar_por_categoria, atualizar_estoque
)
from venda import (
    criar_tabela_vendas, criar_venda, buscar_todos_vendas, buscar_vendas_entre
)

from produto_venda import (
    buscar_produtos_com_estoque_maior_que,
    buscar_vendas_receitas_por_categoria,
    buscar_produtos_mais_vendidos,
    buscar_produtos_estoque_critico
)


def main():
    criar_tabela_produtos()
    criar_tabela_vendas()

    while True:
        print("\n--- MENU ---")
        print("1. Criar produto")
        print("2. Listar todos os produtos")
        print("3. Buscar produto por categoria")
        print("4. Atualizar estoque de um produto")
        print("5. Criar venda")
        print("6. Listar todas as vendas")
        print("7. Buscar vendas por período")
        print("8. Produtos com estoque maior que X")
        print("9. Produtos nunca vendidos ou estoque crítico")
        print("10. Relatório: vendas/receita por categoria")
        print("11. Top produtos mais vendidos")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do produto: ")
            preco = float(input("Preço: "))
            categoria = input("Categoria: ")
            estoque = int(input("Estoque: "))
            criar_produto(nome, preco, categoria, estoque)

        elif opcao == "2":
            produtos = buscar_todos_produtos()
            for p in produtos:
                print(p)

        elif opcao == "3":
            categoria = input("Categoria: ")
            produtos = buscar_por_categoria(categoria)
            for p in produtos:
                print(p)

        elif opcao == "4":
            id_prod = int(input("ID do produto: "))
            estoque = int(input("Novo estoque: "))
            atualizar_estoque(id_prod, estoque)

        elif opcao == "5":
            id_prod = int(input("ID do produto: "))
            qtd = int(input("Quantidade: "))
            criar_venda(id_prod, qtd)

        elif opcao == "6":
            vendas = buscar_todos_vendas()
            for v in vendas:
                print(v)

        elif opcao == "7":
            inicio = input("Data início (YYYY-MM-DD): ")
            fim = input("Data fim (YYYY-MM-DD): ")
            vendas = buscar_vendas_entre(inicio, fim)
            for v in vendas:
                print(v)

        elif opcao == "8":
            qtd = int(input("Quantidade mínima: "))
            produtos = buscar_produtos_com_estoque_maior_que(qtd)
            for p in produtos:
                print(p)

        elif opcao == "9":
            produtos = buscar_produtos_estoque_critico()
            for p in produtos:
                print(p)

        elif opcao == "10":
            dias = int(input("Últimos quantos dias? "))
            rel = buscar_vendas_receitas_por_categoria(dias)
            for r in rel:
                print(r)

        elif opcao == "11":
            top = int(input("Top N produtos: "))
            produtos = buscar_produtos_mais_vendidos(top)
            for p in produtos:
                print(p)

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
