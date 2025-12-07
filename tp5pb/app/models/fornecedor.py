from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from config.database import Base
from .produto_fornecedor_association import Fornecedor_produto

class Fornecedor(Base):
    __tablename__ = "fornecedores"

    id_fornecedor = Column(Integer, primary_key=True)
    nome = Column(String)

    produtos = relationship("Produto", secondary=Fornecedor_produto, back_populates="fornecedores")

    def __init__(self, id_fornecedor, nome):
        self.id_fornecedor = id_fornecedor
        self.nome = nome

    def __str__(self):
        return f"{self.id_fornecedor}, {self.nome}"