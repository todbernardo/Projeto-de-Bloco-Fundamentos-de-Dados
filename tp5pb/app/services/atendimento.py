import datetime
import pandas as pd
from tabulate import tabulate
from repositories.produto_repository import ler_produtos, atualizar_estoque
from utils.inputs import ler_inteiro
from config.database import Session
from services.operacoes_no_banco import salvar_compra_no_banco as salvar_compra
from models import Cliente

def identificar_cliente():
    session = Session()
    try:
        id_cliente_input = int(input("Digite o ID do cliente: \n"))
        
        if id_cliente_input <= 0:
            print("Erro: ID do cliente deve ser um número positivo.")
            return None
        
        cliente_encontrado = session.query(Cliente).filter_by(id_cliente=id_cliente_input).first()

        if cliente_encontrado:
            return cliente_encontrado.id_cliente
        else:
            nome_cliente = f"Cliente {id_cliente_input}"
            novo_cliente_db = Cliente(id_cliente=id_cliente_input, nome=nome_cliente)
    
            session.add(novo_cliente_db)
            session.commit()

            return novo_cliente_db.id_cliente

    except ValueError:
        print("Erro: ID do cliente deve ser um número inteiro.")
        return None
    except Exception as ex:
        session.rollback()
        print(f"Erro ao identificar cliente: {ex}")
        return None
    finally:
        session.close()

def atendimento(cliente_id):
    produtos_comprados = []
    lista_quantidades = []
    
    while True:
        try:
            produto_selecionado = ler_inteiro("\nDigite o ID do produto (0 para finalizar): ")
            if produto_selecionado == 0: 
                break

            produto_info = buscar_produto(produto_selecionado)
            
            if not produto_info:
                print("Produto não encontrado.")
            else:
                qtd_no_carrinho = 0
                for i, prod in enumerate(produtos_comprados):
                    if prod[0] == produto_selecionado:
                        qtd_no_carrinho += lista_quantidades[i]

                estoque_real = produto_info[2]
                estoque_disponivel = estoque_real - qtd_no_carrinho

                if estoque_disponivel <= 0:
                    print(f"Produto indisponível! Estoque: {estoque_real}. No carrinho: {qtd_no_carrinho}.")
                else:
                    quantidade = ler_inteiro(f"Digite a quantidade (Disp: {estoque_disponivel}): ")
                    
                    if quantidade > 0 and quantidade <= estoque_disponivel:
                        lista_quantidades.append(quantidade)
                        produtos_comprados.append(produto_info)
                        print(f"'{produto_info[1]}' adicionado!")
                    else:
                        print("Quantidade excede o estoque.")

        except Exception as e:
            print(f"Erro no atendimento: {e}")

    print("Finalizando atendimento...")

    if not produtos_comprados:
        print("Carrinho vazio.")
        return None

    total_venda = processar_fechamento_compra(produtos_comprados, lista_quantidades, cliente_id)
    
    if total_venda is not None:
        return {"id_cliente": cliente_id, "total": total_venda}
    
    return None

def buscar_produto(id_buscado):
    for produto in ler_produtos():
        if produto[0] == id_buscado:
            return produto 
    return None

def processar_fechamento_compra(produtos_comprados, lista_quantidades, cliente_id):
    tabela = []
    for i, produto in enumerate(produtos_comprados):
        tabela.append({
            'ID_Produto': produto[0],
            'Produto': produto[1],
            'Preço': produto[3],
            'Quantidade': lista_quantidades[i]
        })
    df = pd.DataFrame(tabela)

    df_agrupado = df.groupby(['ID_Produto', 'Produto', 'Preço']).agg(
        Quantidade_Total=('Quantidade', 'sum')
    ).reset_index()

    print("Atualizando estoque...")
    try:
        for i, linha in df_agrupado.iterrows():
            id_do_produto = int(linha['ID_Produto'])
            quantidade_total_comprada = int(linha['Quantidade_Total'])
            atualizar_estoque(id_do_produto, quantidade_total_comprada)
            
        print("Estoque atualizado com sucesso.")
        
        total_compra = (df_agrupado['Preço'] * df_agrupado['Quantidade_Total']).sum()
        
        salvar_compra(df_agrupado, cliente_id) 
        gerar_recibo(df_agrupado, total_compra, cliente_id)
        
        return total_compra
        
    except Exception as e:
        print(f"Erro ao processar compra: {e}")
        print("A compra não foi finalizada. Por favor, tente novamente.")
        return None

def gerar_recibo(df_agrupado, total_compra, cliente_id):
    df_agrupado['Total_Item'] = df_agrupado['Preço'] * df_agrupado['Quantidade_Total']   

    tabela_final = []
    for i, linha in df_agrupado.iterrows():
        tabela_final.append([
            i + 1,                 
            linha['Produto'],          
            linha['Quantidade_Total'],  
            linha['Preço'],             
            linha['Total_Item']         
        ]) 
    
    print(f"""
Cliente {cliente_id}
Data: {datetime.datetime.now().strftime("%d/%m/%Y")} {datetime.datetime.now().strftime("%H:%M")}\n
{tabulate(tabela_final, headers=["Item", "Produto", "Quantidade", "Preço", "Total"])}\n
Itens: {len(tabela_final)} 
Total: R$ {total_compra:.2f}
""")  
    
def gerar_lista_clientes(historico_vendas):
    print("Fechamento do caixa")
    print(f"Data: {datetime.datetime.now().strftime("%d/%m/%Y")} {datetime.datetime.now().strftime("%H:%M")}\n")

    if not historico_vendas:
        print("Nenhuma venda realizada nesta sessão.")
        return
    
    dados_tabela = [[v['id_cliente'], f"R$ {v['total']:.2f}"] for v in historico_vendas]
    
    print(tabulate(dados_tabela, headers=["Cliente", "Total"]))
    print()