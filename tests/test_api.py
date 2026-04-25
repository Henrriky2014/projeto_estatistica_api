import os
from fastapi.testclient import TestClient
from main import app

os.environ["API_KEY"] = "minha-chave-secreta-123"
os.environ["JWT_SECRET_KEY"] = "segredo_teste"

client = TestClient(app)


def test_login_sucesso():
    response = client.post(
        "/api/v1/auth/login",
        json={"usuario": "admin", "senha": "1234"},
        headers={"X-API-Key": "minha-chave-secreta-123"} 
    )

    assert response.status_code == 200


def test_login_falha():
    response = client.post("/api/v1/auth/login", json={
        "usuario": "admin",
        "senha": "errado"
    })

    assert response.status_code == 401