from sqlalchemy import *
from tabulate import tabulate
from repositories.produto_repository import ler_produtos
from utils.inputs import ler_inteiro
from config.database import session
from models import Itens, Produto

def produtos_mais_vendidos():
    try:
        produtos_vendas = session.query(
            Itens.id_produto,
            func.sum(Itens.quantidade).label('total_vendido')
        ).group_by(Itens.id_produto).order_by(func.sum(Itens.quantidade).desc()).all()
        
        if not produtos_vendas:
            print("Nenhuma venda registrada ainda.")
            return
        
        tabela = []
        for id_produto, total_vendido in produtos_vendas:
            produto = session.query(Produto).filter_by(id_produto=id_produto).first()
            if produto:
                tabela.append([
                    produto.id_produto,
                    produto.nome,
                    int(total_vendido)
                ])
        
        print("\n========== PRODUTOS MAIS VENDIDOS ==========\n")
        print(tabulate(tabela, headers=["ID", "Nome", "Quantidade Vendida"]))
        print()
        
    except Exception as e:
        print(f"Erro ao lista produtos mais vendidos: {e}")

def produtos_menos_vendidos():
    try:
        produtos_vendas = session.query(
            Itens.id_produto,
            func.sum(Itens.quantidade).label('total_vendido')
        ).group_by(Itens.id_produto).order_by(func.sum(Itens.quantidade).asc()).all()
        
        if not produtos_vendas:
            print("Nenhuma venda registrada ainda.")
            return
        
        tabela = []
        for id_produto, total_vendido in produtos_vendas:
            produto = session.query(Produto).filter_by(id_produto=id_produto).first()
            if produto:
                tabela.append([
                    produto.id_produto,
                    produto.nome,
                    int(total_vendido)
                ])
        
        print("\n========== PRODUTOS MENOS VENDIDOS ==========\n")
        print(tabulate(tabela, headers=["ID", "Nome", "Quantidade Vendida"]))
        print()
        
    except Exception as e:
        print(f"Erro ao listar produtos menos vendidos: {e}")

def produtos_pouco_estoque():
    while True:
        try:
            limite = ler_inteiro("Digite o limite de estoque para considerar 'pouco estoque': ")
            
            produtos = session.query(Produto).filter(
                Produto.quantidade <= limite,
                not_(Produto.nome.like("[DELETADO]%"))
            ).order_by(Produto.quantidade.asc()).all()
            
            if not produtos:
                print(f"Nenhum produto com estoque menor ou igual a {limite}.")
                break
            
            tabela = []
            for produto in produtos:
                tabela.append([
                    produto.id_produto,
                    produto.nome,
                    produto.quantidade,
                    f"R$ {produto.preco:.2f}"
                ])
            
            print(f"\n========== PRODUTOS COM POUCO ESTOQUE (≤ {limite}) ==========\n")
            print(tabulate(tabela, headers=["ID", "Nome", "Quantidade", "Preço"]))
            print()
            break
            
        except Exception as e:
            print(f"Erro ao listar produtos com pouco estoque: {e}")

def produtos_sem_vendas():
    try:
        todos_produtos = session.query(Produto).filter(not_(Produto.nome.like("[DELETADO]%"))).all()
        
        produtos_sem_vendas = []
        for produto in todos_produtos:
            itens = session.query(Itens).filter_by(id_produto=produto.id_produto).count()
            
            if itens == 0: 
                produtos_sem_vendas.append([
                    produto.id_produto,
                    produto.nome,
                    produto.quantidade,
                    f"R$ {produto.preco:.2f}"
                ])
        
        if not produtos_sem_vendas:
            print("Todos os produtos já foram vendidos pelo menos uma vez.")
            return
        
        print("\n========== PRODUTOS SEM VENDAS ==========\n")
        print(tabulate(produtos_sem_vendas, headers=["ID", "Nome", "Estoque", "Preço"]))
        print()
        
    except Exception as e:
        print(f"Erro ao listar produtos sem vendas: {e}")
            
def fornecedores_produto():
    while True:
        try:
            id_produto = ler_inteiro("Digite o ID do produto: ")
            produto = session.query(Produto).filter_by(id_produto=id_produto).first()
            
            if not produto:
                print("Produto não encontrado.")
                continue
            
            if produto.nome.startswith("[DELETADO]"):
                print("Este produto foi deletado.")
                continue
            
            fornecedores = produto.fornecedores
            
            if not fornecedores:
                print(f"O produto '{produto.nome}' não possui fornecedores associados.")
                break
            
            tabela = []
            for fornecedor in fornecedores:
                tabela.append([
                    fornecedor.id_fornecedor,
                    fornecedor.nome
                ])
            
            print(f"\n========== FORNECEDORES DO PRODUTO: {produto.nome} ==========\n")
            print(tabulate(tabela, headers=["ID", "Nome"]))
            print()
            break
            
        except Exception as e:
            print(f"Erro ao listar fornecedores do produto: {e}")

def mostrar_produtos_fora_estoque():
    try:
        produtos_fora_estoque = []

        print("\nProdutos fora de estoque:\n")
        for produto in ler_produtos():
            if produto[2] < 1:
                produtos_fora_estoque.append(produto[1])
                print(produto[1])

        if len(produtos_fora_estoque) == 0:
            print("Não há produtos fora de estoque.")
            
    except Exception as e:
        print(f"Erro ao listar produtos fora de estoque: {e}")