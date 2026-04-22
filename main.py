from fastapi import FastAPI
from src import api

app = FastAPI(title="API de Estatísticas",description="API para cálculos estatísticos e operações com vetores.",version="0.1.0")
app.include_router(api.router,prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)