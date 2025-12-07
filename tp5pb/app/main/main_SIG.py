import sys
import os

diretorio_atual = os.path.dirname(os.path.abspath(__file__))
diretorio_pai = os.path.dirname(diretorio_atual)
sys.path.append(diretorio_pai)

from ui.menus_SIG import menu_clientes_ou_produtos as menu
from repositories.carregamentos import carregar_fornecedores_e_produtos_no_banco

carregar_fornecedores_e_produtos_no_banco()

while True:
    continuar = menu()
    if not continuar: 
        break