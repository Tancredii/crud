from dados import inventario
import crud

def exibir_menu():
    print("[1] criar item")
    print("[2] listar todos")
    print("[3] Listar ativos")
    print("[4] buscar por nome")
    print("[5] atualizar item")
    print("[6] desativar")
    print("[7] reativar")
    print("[8] Valor total")
    print("[0] sair")

def menu():
    while True:
        exibir_menu()
        opcao = input("Escolha: ")

        if opcao == "1":
            crud.criar_item(inventario)
        elif opcao == "2":
            crud.listar_itens(inventario)
        elif opcao == "3":
            crud.listar_itens(inventario, True)
        elif opcao == "4":
            termo = input("nome ou parte: ")
            itens = crud.buscar_por_nome(inventario, termo)
            if itens:
                crud.listar_itens(itens)
            else:
                print("nenhum item encontrado")
        elif opcao == "5":
            id_item = input("ID: ")
            id_item = int(id_item)
            crud.atualizar_item(inventario, id_item)
        elif opcao == "6":
            id_item = input("ID: ")
            id_item = int(id_item)
            crud.deletar_item(inventario, id_item)
        elif opcao == "7":
            id_item = input("ID: ")
            id_item = int(id_item)
            crud.reativar_item(inventario, id_item)
        elif opcao == "8":
            print("Valor total:", crud.valor_total_em_estoque(inventario))
        elif opcao == "0":
            print("saindo")
            break
        else:
            print("opção inválida")

if __name__ == "__main__": menu()
