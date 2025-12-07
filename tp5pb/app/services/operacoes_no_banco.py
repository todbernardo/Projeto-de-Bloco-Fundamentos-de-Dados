import datetime
from config.database import session
from models import Compras, Itens

def adicionar_fornecedor_no_banco(fornecedor):
    try:
        session.add(fornecedor)
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"Erro ao adicionar fornecedor: {e}")
        raise

def salvar_compra_no_banco(df_agrupado, cliente_id):
    try:
        data_hora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

        ultima_compra = session.query(Compras).order_by(Compras.id_compra.desc()).first()
        proximo_id_compra = 1 if ultima_compra is None else ultima_compra.id_compra + 1

        nova_compra = Compras(
            id_compra=proximo_id_compra,
            data_hora=data_hora,
            id_cliente=cliente_id
        )
        session.add(nova_compra)
        session.flush()

        ultimo_item = session.query(Itens).order_by(Itens.id_item.desc()).first()
        proximo_id_item = 1 if ultimo_item is None else ultimo_item.id_item + 1

        for _, linha in df_agrupado.iterrows():
            session.add(Itens(
                id_item=proximo_id_item,
                quantidade=int(linha["Quantidade_Total"]),
                preco=float(linha["Preço"]),
                id_compra=nova_compra.id_compra,
                id_produto=int(linha["ID_Produto"])
            ))
            proximo_id_item += 1

        session.commit()
        print("Compra salva no banco de dados com sucesso.")

    except Exception as ex:
        session.rollback()
        print(f"Erro ao salvar compra: {ex}")