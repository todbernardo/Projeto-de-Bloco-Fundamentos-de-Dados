from config.database import session
from sqlalchemy import *
from models import Produto

def ler_produtos():
    try:
        produtos = session.query(Produto).filter(not_(Produto.nome.like("[DELETADO]%"))).all()

        lista_produtos = []
        for produto in produtos:
            lista_produtos.append((produto.id_produto, produto.nome, produto.quantidade, produto.preco))
        
        return lista_produtos
        
    except Exception as e:
        print(f"Erro na leitura do banco: {e}")
        return []

def atualizar_estoque(produto_id, quantidade_comprada):
    try:
        produto = session.query(Produto).filter_by(id_produto=produto_id).first()

        if not produto:
            raise ValueError(f"Produto com ID {produto_id} não encontrado.")
        
        if produto.nome.startswith("[DELETADO]"):
            raise ValueError(f"Produto com ID {produto_id} foi deletado e não pode ter estoque atualizado.")
        
        produto.quantidade -= quantidade_comprada
        session.commit()

    except Exception as e:
        session.rollback()
        print(f"Erro ao atualizar estoque: {e}")
        raise
