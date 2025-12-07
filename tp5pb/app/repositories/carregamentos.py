import pandas as pd
from pathlib import Path
from config.database import session, engine
from models import Cliente, Produto, Fornecedor, Fornecedor_produto
from services.operacoes_no_banco import adicionar_fornecedor_no_banco
from utils.leitura_excel import ler_fornecedores_planilha, ler_produtos_planilha

BASE_DIR = Path(__file__).parent.parent
json_path = BASE_DIR / "data" / "clientes.json"
csv_path = BASE_DIR / "data" / "produtos.csv"


def _normalizar_preco(preco_str):
    return preco_str.replace('R$', '').replace('\xa0', '').replace(',', '.')


def carregar_clientes():
    try:
        if session.query(Cliente).count() > 0:
            return
        
        if not json_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {json_path}")
        
        df = pd.read_json(str(json_path), encoding='utf-8')
        
        if df.empty:
            raise ValueError("Arquivo de clientes está vazio")
        
        df.to_sql(
            Cliente.__tablename__,
            engine,
            if_exists='append',
            index=False
        )

    except Exception as e:
        print(f"Erro ao carregar clientes: {e}")
        raise

def carregar_produtos():
    try:
        if session.query(Produto).count() > 0:
            return
        
        if not csv_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {csv_path}")
        
        df = pd.read_csv(str(csv_path), sep=';')
        
        if df.empty:
            raise ValueError("Arquivo de produtos está vazio")
        
        df['preco'] = df['preco'].apply(_normalizar_preco).astype(float)
        df['qtd'] = df['qtd'].astype(int)
        df = df.rename(columns={'qtd': 'quantidade'})
        
        df.to_sql(
            Produto.__tablename__,
            engine,
            if_exists='append',
            index=False
        )
        
    except Exception as e:
        print(f"Erro ao carregar produtos: {e}")
        raise

def carregar_fornecedores(df):
    try:
        if df is None or df.empty:
            raise ValueError("DataFrame de fornecedores está vazio ou é None")
        
        for linha in df.itertuples():
            try:
                fornecedor_existente = session.query(Fornecedor).filter_by(id_fornecedor=linha.id_fornecedor).first()
                
                if not fornecedor_existente:
                    fornecedor = Fornecedor(linha.id_fornecedor, linha.nome)
                    adicionar_fornecedor_no_banco(fornecedor)
            except AttributeError as e:
                print(f"Erro: Linha da planilha não possui os campos esperados (id_fornecedor, nome): {e}")
                continue
            except Exception as e:
                print(f"Erro ao processar fornecedor da linha: {e}")
                continue
                
    except Exception as e:
        print(f"Erro ao carregar fornecedores: {e}")
        raise


def carregar_produtos_fornecedores(df):
    try:
        if df is None or df.empty:
            raise ValueError("DataFrame de produtos-fornecedores está vazio ou é None")
        
        for linha in df.itertuples():
            try:
                associacao_existente = session.query(Fornecedor_produto).filter_by(
                    id_produto=linha.id_produto,
                    id_fornecedor=linha.id_fornecedor
                ).first()
                
                if not associacao_existente:
                    session.execute(Fornecedor_produto.insert().values(id_produto=linha.id_produto, id_fornecedor=linha.id_fornecedor))
            except AttributeError as e:
                print(f"Erro: Linha da planilha não possui os campos esperados (id_produto, id_fornecedor): {e}")
                continue
            except Exception as e:
                print(f"Erro ao processar associação produto-fornecedor da linha: {e}")
                continue
        
        session.commit()
        
    except Exception as e:
        session.rollback()
        print(f"Erro ao carregar produtos-fornecedores: {e}")
        raise

def carregar_fornecedores_e_produtos_no_banco():
    try:
        df_fornecedores = ler_fornecedores_planilha()
        df_produtos = ler_produtos_planilha()

        carregar_fornecedores(df_fornecedores)
        carregar_produtos_fornecedores(df_produtos)
        
    except Exception as e:
        print(f"Erro ao carregar fornecedores e produtos: {e}")
        raise
