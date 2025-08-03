from sqlalchemy import Column, String, Integer, Boolean,Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Customer(Base):
    __tablename__ = "clientes" # tabela de clientes
    # A tabela de clientes armazena informações sobre os clientes que fazem pedidos.

    id = Column(Integer, primary_key=True, index=True) # chave primária, auto incrementável
    # index=True permite que o banco de dados crie um índice para a coluna, melhorando a performance de buscas.
    # unique=True garante que não haverá duplicatas na coluna, ou seja, cada cliente terá
    nome = Column(String, nullable=False) # nome do cliente, não pode ser nulo
    email = Column(String, unique=True, index=True) # email do cliente, deve ser único e indexado para buscas rápidas
    # O email é usado para identificar o cliente e enviar notificações sobre pedidos.
    telefone = Column(String, nullable=True) # telefone do cliente, pode ser nulo
    # O telefone é opcional, mas pode ser usado para contato direto com o cliente.