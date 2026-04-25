
from dotenv import load_dotenv
load_dotenv()

from src.auth import criar_token

from pydantic import BaseModel

from fastapi import FastAPI,APIRouter,HTTPException,Depends
from src.auth import verificar_api_key
from src.schemas import ListaValores, DoisVetores, ResumoEstatistico
from src.algorithms import calculo_media,calculo_mediana,calculo_min,calculo_max,calculo_amp,calculo_var,calculo_dp, calculo_distancia, calculo_multiplicar_por_escalar

app = APIRouter()

class LoginInput(BaseModel):
    usuario: str
    senha: str

from fastapi import HTTPException

@app.post("/auth/login", tags=["Auth"])
def login(dados: LoginInput):
    if dados.usuario != "admin" or dados.senha != "1234":
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = criar_token({
        "sub": dados.usuario,
        "role": "admin"
    })

    return {"access_token": token, "token_type": "bearer"}

@app.get("/", tags=["Geral"],dependencies=[Depends(verificar_api_key)])
def health_check():
    return {"status": "ok", "versao": "0.1.0"}

@app.post("/estatisticas/resumo",tags=["Resumo Estatísticas"], dependencies=[Depends(verificar_api_key)])
def resumo(dados: ListaValores):
    try: 
        return {"Média": calculo_media(dados.valores), "Mediana": calculo_mediana(dados.valores), "Mínimo": calculo_min(dados.valores), "Máximo": calculo_max(dados.valores), "Amplitude": calculo_amp(dados.valores),"Variância": calculo_var(dados.valores), "Desvio Padrão": calculo_dp(dados.valores)}
    except ValueError:
        raise HTTPException(status_code = 422, detail = "Schema inválido!")
    
@app.post("/estatisticas/media", tags=["Média"], summary = "Média dos valores",dependencies=[Depends(verificar_api_key)])
def media(dados:ListaValores):
    return {"Média": calculo_media(dados.valores)}

@app.post("/estatisticas/mediana", tags=["Mediana"], summary = "Mediana dos valores", dependencies=[Depends(verificar_api_key)])
def mediana(dados:ListaValores):
    return {"Mediana": calculo_mediana(dados.valores)}

@app.post("/estatisticas/desvio-padrao", tags=["Desvio Padrão"], summary = "Desvio padrão dos valores", dependencies=[Depends(verificar_api_key)])
def dp(dados:ListaValores):
    return {"Desvio Padrão": calculo_dp(dados.valores)}

@app.post("/vetores/distancia", tags=["Distância de vetores"], summary = "Distância dos valores", dependencies=[Depends(verificar_api_key)])
def dis(dados:DoisVetores):
    return {"Distancia": calculo_distancia(dados.vetor_a,dados.vetor_b)}

@app.post("/vetores/escalar/{valor}", tags=["Multiplicação por escalar"], summary = "Multiplicação dos vetores por um escalar", dependencies=[Depends(verificar_api_key)])
def multiplicar_por_escalar(valor: float, dados:ListaValores):
    return{"Resultado": calculo_multiplicar_por_escalar(dados.valores,valor)}