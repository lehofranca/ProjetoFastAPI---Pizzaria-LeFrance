import sys
import os

# Caminho do script atual
print("Caminho atual:", os.path.dirname(os.path.abspath(__file__)))

# Adiciona ao sys.path para permitir importações relativas
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("sys.path:", sys.path)  # Veja se o diretório do projeto está incluído

from database import engine
from models.customer import Customer

Customer.__table__.create(bind=engine, checkfirst=True)
print("Tabela clientes criada (se não existia) com sucesso!")
