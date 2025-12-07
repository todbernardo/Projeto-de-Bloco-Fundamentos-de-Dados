from sqlalchemy import *
from config.database import session
from models import Itens, Produto, Compras, Cliente
from tabulate import tabulate

def exibir_nota_fiscal(id_compra, id_cliente):
    try:
        compra = session.query(Compras).filter_by(id_compra=id_compra, id_cliente=id_cliente).first()

        if not compra:
            print("Compra não encontrada")
            return
        
        cliente = session.query(Cliente).filter_by(id_cliente=id_cliente).first()
        itens = session.query(Itens).filter_by(id_compra=id_compra).all()

        if not itens:
            print("Compra sem itens.")
            return

        tabela_itens = []
        total_compra = 0

        for i, item in enumerate(itens):
            produto = session.query(Produto).filter_by(id_produto=item.id_produto).first()
            total_item = item.quantidade * item.preco
            total_compra += total_item

            tabela_itens.append([
                i + 1,
                produto.nome if produto else f"Produto ID {item.id_produto}",
                item.quantidade,
                f"R$ {item.preco:.2f}",
                f"R$ {total_item:.2f}"
            ])

        print("========== NOTA FISCAL ==========")
        print(f"Cliente: {cliente.nome} (ID: {cliente.id_cliente})")
        print(f"Data/Hora: {compra.data_hora}")
        print(f"ID da Compra: {compra.id_compra}\n")
        print(tabulate(tabela_itens, headers=["Item", "Produto", "Quantidade", "Preço Unit.", "Total"]))
        print(f"\nTotal da Compra: R$ {total_compra:.2f}")
        input("\nPressione Enter para continuar...")

    except Exception as e:
        print(f"Erro {e}")

