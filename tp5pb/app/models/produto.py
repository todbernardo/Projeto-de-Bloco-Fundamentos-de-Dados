from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from config.database import Base
from .produto_fornecedor_association import Fornecedor_produto

class Produto(Base):
    __tablename__ = "produtos"

    id_produto = Column(Integer, primary_key=True)
    nome = Column(String)
    quantidade = Column(Integer)
    preco = Column(Float)

    fornecedores = relationship("Fornecedor", secondary=Fornecedor_produto, back_populates="produtos")
    itens_compra = relationship("Itens", back_populates="produto_referencia")

    def __init__(self, id_produto, nome, quantidade, preco):
        self.id_produto = id_produto
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco

    def __str__(self):
        return f"{self.id_produto}, {self.nome}, {self.quantidade}, {self.preco}"