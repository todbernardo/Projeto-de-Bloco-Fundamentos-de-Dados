from sqlalchemy import *
from tabulate import tabulate
from datetime import *
from utils.inputs import ler_inteiro
from config.database import session
from controllers.nota_fiscal import *
from models import Cliente, Compras, Itens

def consultar_compras_cliente():
    try:
        id_cliente = ler_inteiro("Digite o ID do cliente para a consulta: ")
        cliente = session.query(Cliente).filter_by(id_cliente=id_cliente).first()

        if not cliente:
            print("Cliente não encontrado")
            return
        
        compras = session.query(Compras).filter_by(id_cliente=id_cliente).all()
        compras_ordenadas = sorted(compras, key=lambda c: datetime.strptime(c.data_hora, "%d/%m/%Y %H:%M"), reverse=True)

        if not compras_ordenadas:
            print(f"{cliente.nome} (ID: {id_cliente}) não tem compras.")
            return

        tabela_compras = []
        for compra in compras_ordenadas:
            itens_compra = session.query(Itens).filter_by(id_compra=compra.id_compra).all()
            total = sum(item.quantidade * item.preco for item in itens_compra)

            tabela_compras.append([
                compra.id_compra,
                compra.data_hora,
                f"R$ {total:.2f}"
            ])

        print(f"\n========== COMPRAS DO CLIENTE: {cliente.nome} ==========\n")
        print(tabulate(tabela_compras, headers=["ID Compra", "Data/Hora", "Total"]))
        print()

        id_compra = ler_inteiro("Digite o ID da compra para ver os detalhes (ou 0 para voltar): ")
        if id_compra != 0:
            exibir_nota_fiscal(id_compra, id_cliente)

    except Exception as e:
        print(f"Erro na consulta: {e}")

def clientes_mais_compram():
    try:
        clientes = session.query(Cliente).all()

        clientes_com_contagem = []
        for cliente in clientes:
            num_compras = session.query(Compras).filter_by(id_cliente=cliente.id_cliente).count()
            
            if num_compras > 0:
                clientes_com_contagem.append({
                    'cliente': cliente,
                    'num_compras': num_compras
                })

        if not clientes_com_contagem:
            print("Nenhum cliente com compras registradas.")
            return

        clientes_com_contagem.sort(key=lambda x: x['num_compras'], reverse=True)

        tabela = []
        for item in clientes_com_contagem:
            tabela.append([
                item['cliente'].id_cliente,
                item['cliente'].nome,
                item['num_compras']
            ])

        print("\n========== CLIENTES QUE MAIS COMPRAM ==========\n")
        print(tabulate(tabela, headers=["ID", "Nome", "Número de Compras"]))
        print()

    except Exception as e:
        print(f"Erro ao listar clientes que mais compram: {e}")

def clientes_mais_gastam():
    try:
        clientes = session.query(Cliente).all()

        clientes_com_total = []
        for cliente in clientes:
            compras = session.query(Compras).filter_by(id_cliente=cliente.id_cliente).all()
            total_gasto = 0

            for compra in compras:
                itens = session.query(Itens).filter_by(id_compra=compra.id_compra).all()
                total_compra = sum(item.quantidade * item.preco for item in itens)
                
                total_gasto += total_compra

            if total_gasto > 0:
                clientes_com_total.append({
                    'cliente': cliente,
                    'total_gasto': total_gasto
                })
        
        if not clientes_com_total:
            print("Nenhum cliente com compras registradas.")
            return

        clientes_com_total.sort(key=lambda x: x['total_gasto'], reverse=True)

        tabela = []
        for item in clientes_com_total:
            tabela.append([
                item['cliente'].id_cliente,
                item['cliente'].nome,
                f"R$ {item['total_gasto']:.2f}"
            ])

        print("\n========== CLIENTES QUE MAIS GASTAM ==========")
        print(tabulate(tabela, headers=["ID", "Nome", "Total Gasto"]))
        print()

    except Exception as e:
        print(f"Erro ao listar clientes que mais gastam: {e}")

def listar_clientes():
    try:
        clientes = session.query(Cliente).all()

        if not clientes:
            print("Nenhum cliente cadastrado ainda.")
            return
        
        tabela_clientes = []
        for cliente in clientes:
            tabela_clientes.append([
                cliente.id_cliente,
                cliente.nome
            ])

        print("\n========== LISTA DE CLIENTES ==========")
        print(tabulate(tabela_clientes, headers=["ID", "Nome"]))
        print()

    except Exception as e:
        print(f"Erro ao listar clientes: {e}")

def listar_clientes_sem_compras():
    try:
        clientes = session.query(Cliente).all()
        
        clientes_sem_compras = []
        for cliente in clientes:
            num_compras = session.query(Compras).filter_by(id_cliente=cliente.id_cliente).count()
            if num_compras == 0:
                clientes_sem_compras.append([
                    cliente.id_cliente,
                    cliente.nome
                ])
        
        if not clientes_sem_compras:
            print("\nTodos os clientes possuem compras registradas.")
            return
        
        print("\n========== CLIENTES SEM COMPRAS ==========\n")
        print(tabulate(clientes_sem_compras, headers=["ID", "Nome"]))
        print()
        
    except Exception as e:
        print(f"Erro ao listar clientes sem compras: {e}")