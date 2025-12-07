from tabulate import tabulate
from repositories.produto_repository import ler_produtos
from services.atendimento import identificar_cliente

def iniciar_atendimento():
    try:
        print("""
========== ATENDIMENTO ==========
[1] - Iniciar atendimento
[2] - Fechar caixa
""")
        comecar = int(input("Escolha uma opção: "))
        cliente_id = None 

        if comecar == 1:
            cliente_id = identificar_cliente()
            
            if cliente_id is None:
                return None, None
            
            print(tabulate(ler_produtos(), headers=["ID", "Produto", "Quantidade", "Preço"]))

        return comecar, cliente_id
    
    except ValueError:
        print("Insira um valor válido.")
        return None, None
    except Exception as e:
        print(f"Erro no atendimento: {e}")
        return None, None
