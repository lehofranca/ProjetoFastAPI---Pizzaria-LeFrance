from fastapi import FastAPI
from passlib.context import CryptContext # Ferramenta para criptografar as senhas 
from dotenv import load_dotenv # Carrega as variáveis de ambientes (.env)
from fastapi.security import OAuth2PasswordBearer # Cria a estrutura de Token Bearer
from fastapi.middleware.cors import CORSMiddleware # Permite requisições de diferentes origens (Cross-Origin Resource Sharing)
from typing import List # Importa o módulo List do typing para permitir a definição de listas tipadas

# Importa o módulo os para interagir com o sistema operacional


import os


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY","").strip() # O método strip remove espaços em branco no início e no final da string
ALGORITHM = os.getenv("ALGORITHM", "").strip() # O método strip remove espaços em branco no início e no final da string
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES").strip())

app = FastAPI()

origins = [
    "http://localhost:3000", # endereço do seu frontend React
    "http://localhost:3001",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3001"
]
# Configuração do CORS (Cross-Origin Resource Sharing) para permitir requisições do frontend

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,     # libera só esse endereço ou ["*"] se quiser liberar geral
    allow_credentials=True,    # permite credenciais (cookies, headers de autenticação, etc)
    allow_methods=["*"],       # libera todos os métodos (GET, POST, etc)
    allow_headers=["*"],       # libera todos os headers (ex: Content-Type, Authorization, etc)
)


# Cria o contexto de criptografia para senhas usando bcrypt
# O bcrypt é um algoritmo de hash de senha que é resistente a ataques de força bruta


bcrypt_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto")
oauth2_schema = OAuth2PasswordBearer(tokenUrl = "auth/login-form")  # Cria o esquema de autenticação OAuth2 com o prefixo "auth/login"

from auth_router import auth_router
from order_routers import order_router
from pizza_router import pizza_router
from customer_routers import customer_router

app.include_router(auth_router)
app.include_router(order_router)
app.include_router(pizza_router)
app.include_router(customer_router)

# Importa o módulo os para interagir com o sistema operacional
 
 
# Framework - Conjunto de ferramentas de uma linguagem de programação que tem suas
# próprias regras. Cria-se um código dentro de um framewor, programa-se dentro do
#framework (neste caso, com a linguagem python), não o inverso.

# para rodar o nosso código , executar no terminal: uvicorn main:app --reload
# para rodar o código em ambiente de produção, executar no terminal: uvicorn main:app --host
# para rodar o código em ambiente virtual,executar : .\venv\Scripts\activate

# endpoint: # é o caminho que o usuário acessa para chegar a uma determinada funcionalidade do sistema.
# dominio.com/pedidos
# www.hastagtreinamentos.com.br/ordens
#/ordens (path)
# Json = formatos de respostas
# """ """  -> Doc String / Orientação de como utilizar a API e os endpoints criados

# Sempre que criado um endpoint, deverá ser criado seu caminho(path) e o tipo de requisição
# Para cada rota que for criada é interessante criar um arquivo específico para ela. 
# Por ex: rota de orders, rota de autenticação, rota de admin, etc.

# Rest APIs - Acessa os endpoints e faz requisições
# Get -> Leitura / Pegar
# Post -> Enviar / Criar
# Put/ Patch -> Editar
# Delete -> Deletar

#  Print para debug
#print("SECRET_KEY:", SECRET_KEY)
#print("ALGORITHM:", ALGORITHM)
#print("ACCESS_TOKEN_EXPIRE_MINUTES:", ACCESS_TOKEN_EXPIRE_MINUTES)


# Migrar banco de dados no terminal:
# criar a migração do banco de dados : alembic revision --autogenerate -m "nome da migração"
# executar a migração do banco de dados: alembic upgrade head

@app.get("/")
def home():
    return {"mensagem": "Bem-vindo à API da Pizzaria do Léo! 🌟 Acesse /docs para ver a documentação."}
# a função do def é definir o que a rota vai fazer, neste caso, retornar uma mensagem de boas-vindas.
# de forma geral o def é usado para definir funções em Python.