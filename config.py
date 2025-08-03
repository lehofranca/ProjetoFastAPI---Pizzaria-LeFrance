import os
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext # Biblioteca para criptografia de senhas


load_dotenv() # Carrega as variáveis de ambiente do arquivo .env

SECRET_KEY = os.getenv("SECRET_KEY", "").strip() # Chave secreta usada para assinar os tokens JWT
ALGORITHM = os.getenv("ALGORITHM", "").strip() # Algoritmo de criptografia usado para assinar os tokens JWT
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30").strip()) # Tempo de expiração do token em minutos

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto") # Contexto de criptografia para senhas, usando bcrypt

oauth2_schema = OAuth2PasswordBearer(tokenUrl="auth/login-form")
# OAuth2PasswordBearer cria um esquema de autenticação OAuth2 com o prefixo "auth/login"    
# O tokenUrl é o endpoint onde o token será gerado, neste caso "auth/login-form"

# o arquivo config.py é usado para armazenar as configurações do projeto, como chaves secretas,
# algoritmos de criptografia e tempo de expiração do token.
