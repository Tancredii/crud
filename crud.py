def proximo_id(inventario):
    if not inventario:
        return 1
    maior = 0
    for item in inventario:
        if item["id"] > maior:
            maior = item["id"]
    return maior + 1

def criar_item(inventario):
    nome = input("nome do item: ")
    if nome == "":
        print("nome não pode ser vazio")
        return

    quantidade = input("quantidade: ")
    preco = input("preco: ")

    if quantidade == "" or preco == "":
        print("preencha quantidade e preço")
        return

    quantidade = int(quantidade)
    preco = float(preco)

    if quantidade < 0 or preco < 0:
        print("nao pode numero negativo")
        return

    item = {"id": proximo_id(inventario), "nome": nome, "quantidade": quantidade, "preco": preco, "ativo": True}
    inventario.append(item)
    print("item criado")

def listar_itens(inventario, somente_ativos=False):
    itens = []
    for i in inventario:
        if somente_ativos:
            if i["ativo"] == True:
                itens.append(i)
        else:
            itens.append(i)

    nomes = []
    for i in itens:
        nomes.append(i["nome"])
    nomes.sort()

    for nome in nomes:
        for item in itens:
            if item["nome"] == nome:
                print(item["id"], item["nome"], item["quantidade"], item["preco"], item["ativo"])

def buscar_por_nome(inventario, termo):
    resultado = []
    for i in inventario:
        if termo.lower() in i["nome"].lower():
            resultado.append(i)
    return resultado

def atualizar_item(inventario, id_item):
    for item in inventario:
        if item["id"] == id_item:
            print("atualizando", item["nome"])
            novo_nome = input("Nome [" + item["nome"] + "]: ")
            if novo_nome != "":
                item["nome"] = novo_nome

            nova_qtd = input("Quantidade [" + str(item["quantidade"]) + "]: ")
            if nova_qtd != "":
                nova_qtd = int(nova_qtd)
                if nova_qtd < 0:
                    print("Quantidade não pode ser negativa")
                    return False
                item["quantidade"] = nova_qtd

            novo_preco = input("preco [" + str(item["preco"]) + "]: ")
            if novo_preco != "":
                novo_preco = float(novo_preco)
                if novo_preco < 0:
                    print("preço não pode ser negativo")
                    return False
                item["preco"] = novo_preco

            print("item atualizado")
            return True
    print("ID não encontrado")
    return False

def deletar_item(inventario, id_item):
    for item in inventario:
        if item["id"] == id_item:
            item["ativo"] = False
            print("item desativado")
            return True
    print("ID não encontrado")
    return False

def reativar_item(inventario, id_item):
    for item in inventario:
        if item["id"] == id_item:
            item["ativo"] = True
            print("item reativado")
            return True
    print("ID não encontrado")
    return False

def valor_total_em_estoque(inventario):
    total = 0
    for i in inventario:
        if i["ativo"] == True:
            total = total + i["quantidade"] * i["preco"]
    return total