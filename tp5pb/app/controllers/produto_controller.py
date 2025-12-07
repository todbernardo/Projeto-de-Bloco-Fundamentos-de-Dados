from tabulate import tabulate
from sqlalchemy import *
from services.consultas_produtos import *
from config.database import session
from models import Fornecedor, Produto, Fornecedor_produto
from utils.inputs import *

def cadastrar_produto():
    while True:
        try:
            id_produto = ler_inteiro("Digite o ID do produto: ")
            
            if id_produto <= 0:
                print("Erro: ID do produto deve ser um número positivo.\n")
                continue
            
            produto_existente = session.query(Produto).filter_by(id_produto=id_produto).first()
            if produto_existente:
                print("Erro: Já existe um produto com este ID.\n")
                continue
            
            nome = input("Digite o nome do produto: ").strip()
            if not nome:
                print("Erro: Nome do produto não pode estar vazio.\n")
                continue
            
            quantidade = ler_inteiro("Digite a quantidade em estoque: ")
            if quantidade < 0:
                print("Erro: Quantidade não pode ser negativa.\n")
                continue
            
            preco = ler_float("Digite o preço do produto: ")
            if preco < 0:
                print("Erro: Preço não pode ser negativo.\n")
                continue
            
            novo_produto = Produto(id_produto=id_produto, nome=nome, quantidade=quantidade, preco=preco)
            session.add(novo_produto)
            session.flush()
            
            while True:
                print("\nDeseja adicionar fornecedores a este produto? (s/n): ", end="")
                adicionar_fornecedor = input().strip().lower()
                
                if adicionar_fornecedor == 's':
                    associar_fornecedores_produto(novo_produto)
                    break
                elif adicionar_fornecedor == 'n':            
                    break
                else:
                    print("Opção inválida.")
                
            session.commit()
            print("Produto cadastrado com sucesso!")
            break
            
        except Exception as e:
            session.rollback()
            print(f"Erro ao cadastrar produto: {e}")

def listar_produtos():
    try:
        produtos = session.query(Produto).all()
        
        if not produtos:
            print("Nenhum produto cadastrado ainda.")
            return
        
        tabela_produtos = []
        for produto in produtos:
            fornecedores = produto.fornecedores
            fornecedores_str = ", ".join([f.nome for f in fornecedores]) if fornecedores else "Nenhum"
            
            tabela_produtos.append([
                produto.id_produto,
                produto.nome,
                produto.quantidade,
                f"R${produto.preco:.2f}",
                fornecedores_str
            ])
        
        print("\n========== LISTA DE PRODUTOS ==========\n")
        print(tabulate(tabela_produtos, headers=["ID", "Nome", "Quantidade", "Preço", "Fornecedores"]))
        input("\nPressione uma Enter para continuar...")
        
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")

def alterar_produto():
    while True:
        try:
            id_produto = ler_inteiro("Digite o ID do produto a ser alterado: ")
            produto = session.query(Produto).filter_by(id_produto=id_produto).first()
            
            if not produto:
                print("Produto não encontrado.")
                continue
            
            print(f"\nProduto atual: {produto.nome}")
            print(f"Quantidade: {produto.quantidade}")
            print(f"Preço: R${produto.preco:.2f}")
            
            fornecedores_atuais = produto.fornecedores
            if fornecedores_atuais:
                print(f"Fornecedores: {', '.join([f.nome for f in fornecedores_atuais])}")
            else:
                print("Fornecedores: nenhum")
            
            nome = input("Digite o novo nome (ou Enter para manter): ").strip()
            if nome:
                produto.nome = nome
            
            quantidade_str = input("Digite a nova quantidade (ou Enter para manter): ").strip()
            if quantidade_str:
                quantidade = int(quantidade_str)
                if quantidade < 0:
                    print("Erro: Quantidade não pode ser negativa.\n")
                    continue
                produto.quantidade = quantidade
            
            preco_str = input("Digite o novo preço (ou Enter para manter): ").strip()
            if preco_str:
                preco = float(preco_str)
                if preco < 0:
                    print("Erro: Preço não pode ser negativo.\n")
                    continue
                produto.preco = preco
            
            print("\nDeseja alterar os fornecedores? (s/n)")
            if input().lower() == 's':
                associar_fornecedores_produto(produto, reassociar=True)
            
            session.commit()
            print("Produto alterado com sucesso!")
            break
            
        except ValueError:
            print("Erro: digite um valor válido. \n")
        except Exception as e:
            session.rollback()
            print(f"Erro ao alterar produto: {e}")

def excluir_produto():
    while True:
        try:
            id_input = input("Digite o ID do produto a ser excluído (ou Enter para cancelar): ").strip()
            
            if not id_input:
                print("Operação cancelada.")
                break
            
            id_produto = int(id_input)
            produto = session.query(Produto).filter_by(id_produto=id_produto).first()
            
            if not produto:
                print("Produto não encontrado.")
                continue
            
            if produto.itens_compra and len(produto.itens_compra) > 0:
                print("Não é possível excluir um produto que já foi comprado.")
                continue

            print(f"Produto: {produto.nome} (ID: {produto.id_produto})")

            session.query(Fornecedor_produto).filter_by(id_produto=produto.id_produto).delete()
            session.delete(produto)
            session.commit()
            print("Produto excluído com sucesso!")
            break
            
        except ValueError:
            print("Erro: digite um valor válido.")
        except Exception as e:
            session.rollback()
            print(f"Erro ao excluir produto: {e}")

def exibir_fornecedores_disponiveis(fornecedores):
    print("\n========== FORNECEDORES DISPONÍVEIS ==========\n")
    tabela_fornecedores = [
        [fornecedor.id_fornecedor, fornecedor.nome] for fornecedor in fornecedores
    ]
    print(tabulate(tabela_fornecedores, headers=["ID", "Nome"]))

def associar_fornecedores_produto(produto, reassociar=False):
    try:
        if reassociar:
            session.query(Fornecedor_produto).filter_by(id_produto=produto.id_produto).delete()
            session.flush()

        fornecedores = session.query(Fornecedor).all()
        if not fornecedores:
            print("Nenhum fornecedor cadastrado. Pulando associação de fornecedores.")
            return

        exibir_fornecedores_disponiveis(fornecedores)

        print("\nDigite os IDs dos fornecedores separados por vírgula (ou Enter para não associar):")
        ids_input = input().strip()
        if not ids_input: return

        ids_fornecedores = [int(id_str.strip()) for id_str in ids_input.split(",")]
        fornecedores_nao_encontrados = []

        for id_fornecedor in ids_fornecedores:
            fornecedor = session.query(Fornecedor).filter_by(id_fornecedor=id_fornecedor).first()
            if not fornecedor:
                fornecedores_nao_encontrados.append(id_fornecedor)
                continue

            existe = session.query(Fornecedor_produto).filter_by(id_produto=produto.id_produto, id_fornecedor=id_fornecedor,).first()

            if not existe:
                session.execute(Fornecedor_produto.insert().values(id_produto=produto.id_produto, id_fornecedor=id_fornecedor,))
        if fornecedores_nao_encontrados:
            print(f"Fornecedor(es) com ID(s) {', '.join(map(str, fornecedores_nao_encontrados))} não encontrado(s).")

        session.flush()

    except ValueError:
        print("Erro: IDs inválidos.")
    except Exception as e:
        print(f"Erro ao associar fornecedores: {e}")
            

