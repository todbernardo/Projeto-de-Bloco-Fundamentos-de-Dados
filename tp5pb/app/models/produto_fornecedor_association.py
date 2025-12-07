from sqlalchemy import Table, Column, Integer, ForeignKey
from config.database import Base

Fornecedor_produto = Table(
    "produto_fornecedor",
    Base.metadata,
    Column("id_fornecedor", Integer, ForeignKey("fornecedores.id_fornecedor"), primary_key=True),
    Column("id_produto", Integer, ForeignKey("produtos.id_produto"), primary_key=True),
)
