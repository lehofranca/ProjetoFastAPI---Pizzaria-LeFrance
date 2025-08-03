from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from models.pizza import Pizza
from schemas import PizzaSchema,PizzaCreateSchema, PizzaResponseSchema
from dependencies import pegar_sessao, verificar_token

pizza_router = APIRouter(
    prefix="/pizzas",
    tags=["pizzas"]
)

# 🔓 GET público - lista todas as pizzas disponíveis (sem autenticação)
@pizza_router.get("/", response_model=List[PizzaSchema])
def listar_pizzas(session: Session = Depends(pegar_sessao)):
    pizzas = session.query(Pizza).all()
    return pizzas

# 🔒 POST - requer token (autenticação)
@pizza_router.post("/", response_model=PizzaSchema, dependencies=[Depends(verificar_token)])
def criar_pizza(pizza: PizzaSchema, session: Session = Depends(pegar_sessao)):
    pizza_existente = session.query(Pizza).filter(Pizza.nome == pizza.nome).first()
    if pizza_existente:
        raise HTTPException(status_code=400, detail="Pizza já cadastrada.")

    nova_pizza = Pizza(
        nome=pizza.nome,
        descricao=pizza.descricao,
        preco=pizza.preco
    )
    session.add(nova_pizza)
    session.commit()
    session.refresh(nova_pizza)
    return nova_pizza

# 🔓 GET público - buscar pizza por ID
@pizza_router.get("/{pizza_id}", response_model=PizzaSchema)
def obter_pizza(pizza_id: int, session: Session = Depends(pegar_sessao)):
    pizza = session.query(Pizza).filter(Pizza.id == pizza_id).first()
    if not pizza:
        raise HTTPException(status_code=404, detail="Pizza não encontrada")
    return pizza
