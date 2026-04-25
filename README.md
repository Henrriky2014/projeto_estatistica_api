# 📊 API de Estatísticas

API REST desenvolvida com **FastAPI** para cálculos estatísticos e
operações com vetores, com suporte a autenticação via **API Key** e
**JWT**.

------------------------------------------------------------------------

## 🚀 Tecnologias

-   Python 3.13
-   FastAPI
-   Uvicorn
-   Pydantic
-   NumPy
-   Pytest
-   python-jose (JWT)
-   python-dotenv

------------------------------------------------------------------------

## 📁 Estrutura do Projeto

projeto_estatistica_api/ │ ├── src/ │ ├── api.py │ ├── auth.py │ ├──
algorithms.py │ ├── schemas.py │ ├── tests/ │ ├── test_api.py │ ├──
test_algorithms.py │ ├── main.py ├── .env └── README.md

------------------------------------------------------------------------

## ▶️ Executando a API

python -m uvicorn main:app --reload

Acesse: http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## 📌 Endpoints

### Geral

GET /api/v1/

### Estatísticas

POST /api/v1/estatisticas/resumo\
POST /api/v1/estatisticas/media\
POST /api/v1/estatisticas/mediana\
POST /api/v1/estatisticas/desvio-padrao

### Vetores

POST /api/v1/vetores/distancia\
POST /api/v1/vetores/escalar/{valor}

------------------------------------------------------------------------

## 🧪 Testes

pytest -v

------------------------------------------------------------------------
