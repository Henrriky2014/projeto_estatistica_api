from fastapi import FastAPI, Depends
from src import api
from src.auth import verificar_api_key

app = FastAPI(title="API de Estatísticas",
            description="API para cálculos estatísticos e operações com vetores.",
            version="0.1.0")
app.include_router(api.app,
                   prefix="/api/v1",
                   dependencies=[Depends(verificar_api_key)])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)