from sqlalchemy import Column, String, Integer, Boolean,Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class ItemPedido(Base):
     __tablename__ = "itens_pedido"
     
     id = Column("id", Integer, primary_key=True, autoincrement=True)
     quantidade = Column ("quantidade", Integer)
     sabor = Column("sabor", String)
     tamanho = Column("tamanho", String)
     preco_unitario = Column("preco_unitario", Float)
     pedido = Column("pedido", Integer, ForeignKey("pedidos.id"))

     
    
     def  __init__ (self,quantidade, sabor, tamanho, preco_unitario, pedido): 
        
         self.quantidade = quantidade
         self.sabor = sabor
         self.tamanho = tamanho
         self.preco_unitario = preco_unitario
         self.pedido = pedido
     
