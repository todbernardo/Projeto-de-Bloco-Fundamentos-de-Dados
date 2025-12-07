import sys
import os

diretorio_atual = os.path.dirname(os.path.abspath(__file__))
diretorio_pai = os.path.dirname(diretorio_atual)
sys.path.append(diretorio_pai)

from services.consultas_produtos import mostrar_produtos_fora_estoque
from utils.web_scraping import *
from ui.menus_caixa import iniciar_atendimento
from services.atendimento import atendimento, gerar_lista_clientes
from repositories.carregamentos import carregar_clientes, carregar_produtos

from config.database import Base, engine
Base.metadata.create_all(engine)

construir_csv()
carregar_clientes()
carregar_produtos()

historico_sessao = []

while True:
    resultado_menu = iniciar_atendimento()
    
    if resultado_menu is None:
        continue

    comecar_result, cliente_id = resultado_menu

    if comecar_result == 1: 
        if cliente_id:
            dados_venda = atendimento(cliente_id)
            
            if dados_venda:
                historico_sessao.append(dados_venda)

    elif comecar_result == 2:
        break
    else:
        print("Comando inválido.\n")

gerar_lista_clientes(historico_sessao)
mostrar_produtos_fora_estoque()


 