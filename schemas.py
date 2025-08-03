from pydantic import BaseModel
from typing import Optional, List

# ------------------ USUÁRIO ------------------
class UsuarioSchema(BaseModel):
    nome: str
    email: str
    senha: str
    ativo: Optional[bool]
    admin: Optional[bool]

    class Config:
        orm_mode = True
        from_attributes = True


# ------------------ LOGIN ------------------
class LoginSchema(BaseModel):
    email: str
    senha: str

    class Config:
        orm_mode = True
        from_attributes = True


# ------------------ PEDIDO ------------------
class PedidoSchema(BaseModel):
    usuario: int

    class Config:
        orm_mode = True
        from_attributes = True


class ItemPedidoSchema(BaseModel):
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float

    class Config:
        orm_mode = True
        from_attributes = True


class ResponsePedidoSchema(BaseModel):
    id: int
    status: str
    preco: float
    itens: Optional[List[ItemPedidoSchema]] = []

    class Config:
        orm_mode = True
        from_attributes = True


# ------------------ PIZZA ------------------
class PizzaSchema(BaseModel):
    id: int
    nome: str
    descricao: str
    preco: float

    class Config:
        orm_mode = True
        from_attributes = True


class PizzaCreateSchema(BaseModel):
    nome: str
    descricao: str
    preco: float

    class Config:
        orm_mode = True
        from_attributes = True
        
class PizzaResponseSchema(BaseModel):
    id: int
    nome: str
    descricao: str
    preco: float

    class Config:
        orm_mode = True
        from_attributes = True
       


# (Opcional) para listagens simples
class PizzaSimples(BaseModel):
    id: int
    nome: str
    preco: float

    class Config:
        orm_mode = True
        from_attributes = True


class CustomerSchema(BaseModel):
    nome: str
    email: str

    class Config:
        
        from_attributes = True
class CustomerResponse(CustomerSchema):
    id: int

    class Config:
        
        from_attributes = True