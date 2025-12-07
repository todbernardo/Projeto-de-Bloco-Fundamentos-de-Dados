import pandas as pd
from pathlib import Path

DIR = Path(__file__).parent.parent
EXCEL_PATH = DIR / "data" / "planilha_fornecedores.xlsx"


def ler_fornecedores_planilha():
    try:
        if not EXCEL_PATH.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {EXCEL_PATH}")
        
        if not EXCEL_PATH.is_file():
            raise ValueError(f"O caminho não é um arquivo: {EXCEL_PATH}")
        
        df = pd.read_excel(str(EXCEL_PATH), sheet_name="fornecedores")
        
        if df.empty:
            raise ValueError("A planilha 'fornecedores' está vazia")
        
        return df
    
    except Exception as e:
        print(f"Erro ao ler planilha de fornecedores: {e}")
        raise


def ler_produtos_planilha():
    try:
        if not EXCEL_PATH.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {EXCEL_PATH}")
        
        if not EXCEL_PATH.is_file():
            raise ValueError(f"O caminho não é um arquivo: {EXCEL_PATH}")
        
        df = pd.read_excel(str(EXCEL_PATH), sheet_name="produtos-fornecedores")
        
        if df.empty:
            raise ValueError("A planilha 'produtos-fornecedores' está vazia")
        
        return df
        
    except Exception as e:
        print(f"Erro ao ler planilha de produtos-fornecedores: {e}")
        raise
