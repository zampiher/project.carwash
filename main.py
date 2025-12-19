from datetime import datetime, timedelta
vagas = []
contador_id = 1
def criar_vaga(nome, carro, preco):
    global contador_id
    vaga = {
        "id": contador_id,
        "nome": nome,
        "carro": carro,
        "preco": preco,
        "data_inicio": datetime.now()
    }
    vagas.append(vaga)
    contador_id += 1
    print("Vaga criada com sucesso!")
def listar_vagas():
    if not vagas:
        print("Nenhuma vaga registrada.")
    else:
        for v in vagas:
            dias = (datetime.now() - v["data_inicio"]).days
            print(f"ID: {v['id']} | Nome: {v['nome']} | Carro: {v['carro']} | Preço: R${v['preco']} | Dias ocupada: {dias}")
def atualizar_vaga(vaga_id, novo_nome=None, novo_carro=None, novo_preco=None):
    for v in vagas:
        if v["id"] == vaga_id:
            if novo_nome:
                v["nome"] = novo_nome
            if novo_carro:
                v["carro"] = novo_carro
            if novo_preco:
                v["preco"] = novo_preco
            print("✅ Vaga atualizada!")
            return
    print("❌ Vaga não encontrada.")
def deletar_vaga(vaga_id):
    global vagas
    vagas = [v for v in vagas if v["id"] != vaga_id]
    print("✅ Vaga deletada (se existia).")
def verificar_notificacoes():
    for v in vagas:
        if datetime.now() >= v["data_inicio"] + timedelta(days=30):
            print(f"⚠️ Vaga {v['id']} ({v['noem']}) precisa de pagamento! (R$`{v['preco']})")
def menu():
    while True:
        print("\n--- MENU VAGAS ---")
        print("1 - Criar vaga")
        print("2 - Lista de vagas")
        print("3 - Atualizar vaga")
        print("4 - Deletar uma vaga")
        print("5 - Notificaçoes")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            nome = input("Nome do proprietário: ")
            carro = input("Modelo do carro: ")
            preco = float(input("Preço da vaga: "))
            criar_vaga(nome, carro, preco) 
        elif opcao == "2":
            listar_vagas()  
        elif opcao == "3":
            vaga_id = int(input("ID da vaga: "))
            novo_nome = input("Novo nome do proprietário (deixe vazio para não alterar): ")
            novo_carro = input("Novo modelo do carro (deixe vazio para não alterar): ")
            novo_preco = input("Novo preço da vaga (deixe vazio para não alterar): ")
            if novo_nome == "":
                novo_nome = None
            if novo_carro == "":
                novo_carro = None
            if novo_preco == "":
                novo_preco = None
            else:
                novo_preco = float(novo_preco)
            atualizar_vaga(vaga_id, novo_nome, novo_carro, novo_preco)
        elif opcao == "4":
            vaga_id = int(input("ID da vaga: "))
            deletar_vaga(vaga_id)
        elif opcao == "5":
            verificar_notificacoes()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")
menu()