from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_read_existing_item():
    """
    Teste de sucesso: Espera status 200 e o JSON correto para o item 1.
    """
    response = client.get("/items/1")
    
    assert response.status_code == 200
    assert response.json() == {"item_id": 1, "name": "Item Teste"}

def test_read_nonexistent_item():
    """
    Teste de falha esperada: Espera status 404 e mensagem de erro para item inexistente.
    """
    response = client.get("/items/999")
    
    assert response.status_code == 404
    assert response.json() == {"detail": "Item não existe"}