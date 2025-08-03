# tests/test_clientes.py

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

cliente_exemplo = {
   "nome": "Amado Soares",
   "email": "amadoso@gmail.com"
}

def test_criar_cliente():
    response = client.post("/clientes", json=cliente_exemplo)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data 
    assert data["nome"] == cliente_exemplo["nome"]
    assert data["email"] == cliente_exemplo["email"]
    
    
    # No terminal, dentro da pasta do seu projeto FastAPI, rode: pytest tests/test_clientes.py -v
    
    
# def test_criar_cliente_existente():
#     response = client.post("/clientes", json=cliente_exemplo)
#     assert response.status_code == 400
#     assert response.json() == {"detail": "Email do usuário ja cadastrado"}
# from pydantic import BaseModel
# from typing import Optional 
# from models import Customer
# class CustomerSchema(BaseModel):
#     nome: str
#     email: str

#     class Config:
#         orm_mode = True
#         from_attributes = True  