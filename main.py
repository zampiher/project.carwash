from datetime import datetime, timedelta 
import psycopg
from psycopg.rows import dict_row
class DatabaseConnection:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            print("Conectando ao banco pela primeira vez...")
            cls._instance = psycopg.connect("dbname=postgres user=postgres password=postgres")
        return cls._instance

conn = DatabaseConnection()
cur = conn.cursor(row_factory=dict_row)

vagas = []
contador_id = 1
def criar_vaga(nome, carro, preco):
    global contador_id
    vaga = {
        "id": contador_id,
        "nome": nome,
        "carro": carro,
        "preco": preco,
        "data_inicio": datetime.now()}
    cur.execute(
        "INSERT INTO vagas (nome, carro, preco, data_inicio) VALUES (%s, %s, %s, %s)",
        (nome, carro, preco, datetime.now()))
    conn.commit()
    vagas.append(vaga)
    contador_id += 1
    print("Vaga criada com sucesso!")

def listar_vagas():
    cur.execute("SELECT * FROM vagas WHERE deletado_em IS NULL")
    records = cur.fetchall()
    if not records:
        print("Nenhuma vaga registrada.") 
    for record in records:
        dias = (datetime.now() - record["data_inicio"]).days
        print(f"Vaga de ID {record['id']} - Nome {record['nome']} - Carro {record['carro']} - Total: R$ {record['preco']} - Dias: {dias}")

def atualizar_vaga(vaga_id, novo_nome=None, novo_carro=None, novo_preco=None):   
    cur.execute("SELECT id FROM vagas WHERE id = %s", (vaga_id,))
    if not cur.fetchone():
        print("❌ Vaga não encontrada no banco de dados.")
        return
    if novo_nome:
        cur.execute("UPDATE vagas SET nome = %s WHERE id = %s", (novo_nome, vaga_id))
    if novo_carro:
        cur.execute("UPDATE vagas SET carro = %s WHERE id = %s", (novo_carro, vaga_id))
    if novo_preco:
        cur.execute("UPDATE vagas SET preco = %s WHERE id = %s", (novo_preco, vaga_id))
    conn.commit()
    print("✅ Vaga atualizada com sucesso no banco!")

def deletar_vaga(vaga_id):
    cur.execute("UPDATE vagas SET deletado_em = CURRENT_TIMESTAMP WHERE id = %s AND deletado_em IS NULL", (vaga_id,))
    if cur.rowcount > 0:
        conn.commit()
        print(f"✅ Vaga {vaga_id} movida para a lixeira.")
    else:
        print("❌ Vaga não encontrada ou já deletada.")

def verificar_notificacoes():
    cur.execute("SELECT id, nome, preco FROM vagas WHERE data_inicio <= CURRENT_TIMESTAMP - INTERVAL '30 days' AND deletado_em IS NULL")
    notificacoes = cur.fetchall()
    if notificacoes:
        for notificacao in notificacoes:
            print(f"⚠️ Vaga {notificacao['id']} ({notificacao['nome']}) precisa de pagamento! (R$ {notificacao['preco']})")
    else:
        print("Nenhuma vaga precisa de pagamento.")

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