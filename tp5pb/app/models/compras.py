from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class Compras(Base):
    __tablename__ = "compras"

    id_compra = Column(Integer, primary_key=True)
    data_hora = Column(String)
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"))
    
    cliente = relationship("Cliente", back_populates="compras")
    itens = relationship("Itens", cascade="all, delete-orphan", back_populates="compra")

    def __init__(self, id_compra, data_hora, id_cliente):
        self.id_compra = id_compra
        self.data_hora = data_hora
        self.id_cliente = id_cliente

    def __str__(self):
        return f"{self.id_compra}, {self.data_hora}, {self.id_cliente}"