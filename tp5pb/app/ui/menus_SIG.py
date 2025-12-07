from controllers.produto_controller import *
from services.consultas_clientes import *
from services.consultas_produtos import *
from utils.inputs import ler_inteiro

def menu_clientes_ou_produtos():
    try:
        print("""
========== ADMINISTRAÇÃO ==========
[1] - Clientes
[2] - Produtos
[3] - Sair
""")
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            menu_clientes_com_ou_sem_compras()           
        elif opcao == 2:
            menu_admin()
        elif opcao == 3:
            print("Saindo do sistema...")
            return False  
        else:
            print("Comando inválido.")
        
        return True 

    except ValueError:
        print("Insira um valor válido.")
        return True
    except Exception as e:
        print(f"Erro ao exibir menu: {e}")
        return True

def menu_clientes_com_ou_sem_compras():
    while True:
        try:
            print("""
========== CLIENTES ==========
[1] - Clientes com compras
[2] - Clientes sem compras
[3] - Voltar
    """)
            opcao = ler_inteiro("Escolha uma opção: ")

            if opcao == 1:
                menu_clientes_compras()
            elif opcao == 2:
                listar_clientes_sem_compras()
                input("Pressione uma Enter para continuar...")
            elif opcao == 3:
                break
            else:
                print("Comando inválido.")
                continue

        except Exception as e:
            print(f"Erro ao carregar menu ou ao listar clientes sem compras: {e}")

def menu_clientes_compras():
    while True:
        try:
            print("""
========== CLIENTES COM COMPRAS ==========
[1] - Consultar compras de um cliente
[2] - Clientes que mais compram
[3] - Clientes que mais gastam
[4] - Voltar
""")
            opcao = ler_inteiro("Escolha uma opção: ")

            if opcao == 1:
                consultar_compras_cliente()
            elif opcao == 2:
                clientes_mais_compram()
                input("Pressione uma Enter para continuar...")
            elif opcao == 3:
                clientes_mais_gastam()
                input("Pressione uma Enter para continuar...")
            elif opcao == 4:
                break
            else:
                print("Comando inválido")
                continue

        except Exception as e:
            print(f"Erro ao carregar consulta: {e}")

def menu_admin():
    while True:
        try:
            print("""
========== PRODUTOS ==========
[1] - Acessar CRUD 
[2] - Consultas
[3] - Voltar
""")
            opcao = ler_inteiro("Escolha uma opção: ")
            
            if opcao == 1:
                menu_crud()
            elif opcao == 2:
                menu_consultas_produtos()
            elif opcao == 3:
                break
            else:
                print("Comando inválido")
                continue
              
        except Exception as e:
            print(f"Erro ao carregar menu: {e}")

def menu_crud():
    try:
        print("""
========== CRUD DE PRODUTOS ==========
[1] - Cadastrar produto
[2] - Listar produtos
[3] - Alterar produto
[4] - Excluir produto
[5] - Voltar
""")
        opcao = ler_inteiro("Escolha uma opção: ")
        
        if opcao == 1:
            cadastrar_produto()
        elif opcao == 2:
            listar_produtos()
        elif opcao == 3:
            alterar_produto()
        elif opcao == 4:
            excluir_produto()
        elif opcao == 5:
            return
        else:
            print("Comando inválido")

    except Exception as e:
        print(f"Erro ao executar ação: {e}")

def menu_consultas_produtos():
    while True:
        try:
            print("""
========== CONSULTAS DE PRODUTOS ==========
[1] - Produtos mais vendidos
[2] - Produtos menos vendidos
[3] - Produtos com pouco estoque
[4] - Produtos sem vendas (extra)
[5] - Fornecedores de um produto
[6] - Voltar
    """)
            opcao = ler_inteiro("Escolha uma opção: ")
            
            if opcao == 1:
                produtos_mais_vendidos()
                input("Pressione uma Enter para continuar...")
            elif opcao == 2:
                produtos_menos_vendidos()
                input("Pressione uma Enter para continuar...")
            elif opcao == 3:
                produtos_pouco_estoque()
                input("Pressione uma Enter para continuar...")
            elif opcao == 4:
                produtos_sem_vendas()
                input("Pressione uma Enter para continuar...")
            elif opcao == 5:
                fornecedores_produto()
                input("Pressione uma Enter para continuar...")
            elif opcao == 6:
                return
            else:
                print("Comando inválido")
                continue 
        
        except Exception as e:
            print(f"Erro ao carregar consulta: {e}")