# create_db.py

from database import Base, engine

# Importa todos os modelos usados no sistema
from models.customer import Customer
from models.pizza import Pizza
from models.user import User
from models.order import Order  # 👈 Novo modelo adicionado

# Cria as tabelas no banco (sem apagar dados existentes)
Base.metadata.create_all(bind=engine)

print("Banco de dados criado com sucesso!")



# Dica para SQLite
# Se estiver usando SQLite, você pode até abrir o .db com DB Browser for SQLite e ver que as tabelas permanecem intactas após vários create_all().

#  Conclusão
# Você pode rodar create_db.py sempre que adicionar um novo modelo, sem medo de sobrescrever ou duplicar as tabelas existentes.