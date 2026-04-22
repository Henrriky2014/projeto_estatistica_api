from fastapi import FastAPI,APIRouter,HTTPException
from src.schemas import ListaValores, DoisVetores, ResumoEstatistico
from src.algorithms import calculo_media,calculo_mediana,calculo_min,calculo_max,calculo_amp,calculo_var,calculo_dp, calculo_distancia, calculo_multiplicar_por_escalar

router = APIRouter()

@router.get("/", tags=["Geral"])
def health_check():
    return {"status": "ok", "versao": "0.1.0"}

@router.post("/estatisticas/resumo",tags=["Resumo Estatísticas"])
def resumo(dados: ListaValores):
    # if len(dados.valores) < 2:
    #     raise HTTPException(status_code = 400, detail = "A lista precisa ter pelo menos 2 valores")
    try: 
        return {"Média": calculo_media(dados.valores), "Mediana": calculo_mediana(dados.valores), "Mínimo": calculo_min(dados.valores), "Máximo": calculo_max(dados.valores), "Amplitude": calculo_amp(dados.valores),"Variância": calculo_var(dados.valores), "Desvio Padrão": calculo_dp(dados.valores)}
    except ValueError:
        raise HTTPException(status_code = 400, detail = "Schema inválido!")
    
@router.post("/estatisticas/media", tags=["Média"])
def media(dados:ListaValores):
    return {"Média": calculo_media(dados.valores)}

@router.post("/estatisticas/mediana", tags=["Mediana"])
def mediana(dados:ListaValores):
    return {"Mediana": calculo_mediana(dados.valores)}

@router.post("/estatisticas/desvio-padrao", tags=["Desvio Padrão"])
def dp(dados:ListaValores):
    return {"Desvio Padrão": calculo_dp(dados.valores)}

@router.post("/vetores/distancia", tags=["Distância de vetores"])
def dis(dados:DoisVetores):
    return {"Distancia": calculo_distancia(dados.vetor_a,dados.vetor_b)}

@router.post("/vetores/escalar/{valor}", tags=["Multiplicação por escalar"])
def multiplicar_por_escalar(valor: float, dados:ListaValores):
    return{"Resultado": calculo_multiplicar_por_escalar(dados.valores,valor)}