from fastapi import Depends, HTTPException
from config import SECRET_KEY, ALGORITHM, oauth2_schema
from sqlalchemy.orm import sessionmaker, Session
from models import Usuario
from jose import jwt, JWTError
from database import SessionLocal

# def pegar_sessao():
#     try:    
#         Session  = sessionmaker(bind=db) # cria uma sessão para interagir com o banco de dados
#         # Session é uma classe que permite criar sessões para interagir com o banco de dados.
#         session = Session() # cria uma instância da sessão
#         yield session # retorna a sessão para ser usada na rota
#         # yield é usado para retornar a sessão para ser usada na rota, e depois fechar a sessão.
#         # Isso é útil para garantir que a sessão seja fechada após o uso, evitando vazamentos de memória.
#     #except  - Realiza outra função caso a primeira tenha dado errado, mas não usaremos aqui
#     finally: #executa função independente do resultado do try dar certo ou não, o que permite finalizar a sessão dessa dependencia. 
#         session.close() # fecha a sessão após o uso
# obs: este bloco de códigos usava extensão da biblioteca importada ( Session = sessionmaker(bind=db) ). O SessionLocal definido em database.py. Basta usá-lo diretamente!
        
def pegar_sessao(): # função para obter uma sessão do banco de dados
    db = SessionLocal() # cria uma instância da sessão do banco de dados
    # SessionLocal é uma classe que permite criar sessões para interagir com o banco de dados
    try:
        # executa a função que será usada como dependência nas rotas
        # Essa função é usada para obter uma sessão do banco de dados e garantir que ela seja fechada após o uso.
        yield db # retorna a sessão para ser usada na rota
    finally: 
        # executa a função independente do resultado do try dar certo ou não, o que permite
        db.close()
        # finalizar a sessão dessa dependência.
# Dependência para verificar o token JWT e obter o usuário autenticado
# Essa função é usada como uma dependência nas rotas que precisam de autenticação.

       
def verificar_token(token: str = Depends(oauth2_schema), session: Session = Depends(pegar_sessao)):
    try:
        # decodifica o token
        dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
        id_usuario = int(dic_info.get("sub")) # se existir o sub, pega o id do usuário
    except JWTError as erro:
        print(erro)
        raise HTTPException(status_code=401, detail="Token inválido ou expirado - Acesso Negado. Verifique a validade do token.")
    # verifica se o token é válido
    # extrai o id do usuário do token
    usuario = session.query(Usuario).filter(Usuario.id==id_usuario).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Usuário não encontrado - Acesso Inválido")
    return usuario
        