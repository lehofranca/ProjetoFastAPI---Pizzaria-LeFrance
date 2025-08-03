from sqlalchemy import Column, String, Integer, Boolean,Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Pizza(Base):
    __tablename__ = "pizzas"
    id = Column(Integer, primary_key=True, index=True) # id da pizza, chave primária, auto incrementável
    # index=True permite que o banco de dados crie um índice para a coluna, melhorando a performance de buscas.
    # unique=True garante que não haverá duplicatas na coluna, ou seja, cada pizza terá um nome único.
    nome = Column(String, unique=True, index=True) # nome da pizza, deve ser único
    descricao = Column(String) # descrição da pizza
    preco = Column(Float) # preço da pizza, do tipo float (número decimal)
    
    def __init__(self, nome, descricao, preco): # construtor da classe Pizza
    
        self.nome = nome # nome da pizza
        self.descricao = descricao # descrição da pizza
        self.preco = preco  # preço da pizza