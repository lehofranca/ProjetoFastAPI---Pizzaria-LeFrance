from sqlalchemy import Column, String, Integer, Boolean,Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Pedido (Base):
    __tablename__ = "pedidos"
    
    #STATUS_PEDIDOS = (
       # ("PENDENTE", "PENTENDE"),
       # ("CANCELADO","CANCELADO"),
       # ("FINALIZADO", "FINALIZADO")
        
       # ) 
       #(chave, valor) - lista de tuplas ou tuplas de tuplas; Após importo choice type é possivel determinar uma regra pra string de status pedido
        # Na pratica, se tentar colocar qqr outro status na coluna status, não vai funcionar.
        #Garantia da integridade do banco de dados
    
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String) # pendente, cancelado e finalizado
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    preco = Column("preco", Float)
    itens = relationship("ItemPedido",cascade="all, delete")
    # cacade permite que, ao deletar um pedido, todos os itens relacionados a ele também sejam deletados. 
    # backref permite acessar os itens do pedido a partir do pedido, e o pedido a partir dos itens.
    
    def __init__(self, usuario, status ="PENDENTE", preco=0):
        self.status = status
        self.usuario = usuario
        self.preco = preco
        
    def calcular_preco(self):
  
        # Método para calcular o preço total do pedido.
        # Deve ser chamado sempre que um item for adicionado ou removido do pedido.
       
        # Percorrer todos os itens do pedido 
        # Somar todos os itens do pedido
        # Editar no campo "preço" o valor final do pedido
        preco_pedido = 0
        #for item in self.itens:   
        # preco_item = item.preco_unitario * item.quantidade
        # preco_pedido += preco_item
        
            # Aqui você pode implementar a lógica para calcular o preço total do pedido
            # Por exemplo, somando os preços de todos os itens do pedido
           
        # Atualiza o preço do pedido total
        # Aqui você pode implementar a lógica para calcular o preço total do pedido
        # Por exemplo, somando os preços de todos os itens do pedido
        
    # o codigo comentado acima é um exemplo de como calcular o preço do pedido, mas não está implementado.
        self.preco = sum(item.preco_unitario * item.quantidade for item in self.itens) 
        #for itens in self.itens: # Percorre todos os itens do pedido (lista de itens)