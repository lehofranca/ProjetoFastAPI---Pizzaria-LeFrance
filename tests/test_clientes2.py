import uuid 

def test_criar_cliente():
    email_unico = f"teste_{uuid.uuid4().hex[:8]}@example.com" # Gera um email único para cada teste
    # o uso de hex.[8] garante que o email seja único e não cause conflitos com outros testes
    
    cliente_exemplo  = {
        "nome": "Amado Soares",
        "email": email_unico
    }
    
    
    response = client.post("/clientes", json=cliente_exemplo)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["nome"] == cliente_exemplo["nome"]
    assert data["email"] == cliente_exemplo["email"]
    
    
    # Isso vai evitar repetição e garantir que cada execução do teste insira um registro novo com email diferente.
    # Quando faz .hex[:6], está pegando só os 6 primeiros caracteres dessa string
    # Isso é útil para garantir que o email seja único e não cause conflitos com outros testes que possam estar rodando simultaneamente.
    
    # o papel do assert é verificar se o status code da resposta é 200 (OK) e se os dados retornados contêm o ID, nome e email corretos do cliente criado.
    # o pael do yield uuid é garantir que o email seja único para cada teste, evitando conflitos com outros testes que possam estar rodando simultaneamente.
    # No terminal, dentro da pasta do seu projeto FastAPI, rode: pytest tests/test_clientes2.py -v