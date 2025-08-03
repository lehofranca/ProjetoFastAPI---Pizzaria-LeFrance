# routers/customer_router.py

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from models import Customer
from database import get_db
from schemas import CustomerSchema, CustomerResponse  # mais direto e seguro

customer_router = APIRouter()

# # Rota para criar cliente
# @customer_router.post("/clientes", response_model=CustomerResponse)
# def criar_cliente(cliente: CustomerSchema, db: Session = Depends(get_db)):
#     novo_cliente = Customer(**cliente.dict())
#     db.add(novo_cliente)
#     db.commit()
#     db.refresh(novo_cliente)
#     return JSONResponse(content={
#         "mensagem": "Cliente cadastrado com sucesso!",
#         "cliente": novo_cliente.__dict__  # Retorna o cliente criado
#     })



@customer_router.post("/clientes", response_model=CustomerResponse) # Rota para criar cliente 

def criar_cliente(cliente: CustomerSchema, db: Session = Depends(get_db)): 
    try: #
        novo_cliente = Customer(**cliente.dict()) # Cria um novo cliente usando os dados do schema
        db.add(novo_cliente) # Adiciona o novo cliente à sessão do banco de dados
        db.commit() # Confirma as alterações no banco de dados
        db.refresh(novo_cliente) # Atualiza o objeto novo_cliente com os dados do banco de dados
         # Retorna o cliente criado como resposta
        return novo_cliente 
    except Exception as e: # Captura qualquer exceção que ocorra durante o processo
        print("❌ ERRO AO CRIAR CLIENTE:", e) # Imprime o erro no console para depuração
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}") # Lança uma exceção HTTP 500 com a mensagem de erro
