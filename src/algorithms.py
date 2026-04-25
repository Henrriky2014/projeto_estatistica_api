import numpy as np

def calculo_media(valores: list[float]):
    return float(np.mean(valores))

def calculo_mediana(valores:list[float]): 
    return float(np.median(valores))

def calculo_min(valores:list[float]):
    return np.min(valores)

def calculo_max(valores:list[float]):
    return np.max(valores)

def calculo_amp(valores:list[float]):
    return float(np.max(valores) - np.min(valores))

def calculo_var(valores:list[float]):
    return round(np.var(valores),1)

def calculo_dp(valores:list[float]):
    return round(np.sqrt(np.var(valores)),1)

def calculo_distancia(vetor_a:list[float],vetor_b:list[float]):
    a = np.array(vetor_a)
    b = np.array(vetor_b)
    return round(np.linalg.norm(a - b),1)

def calculo_multiplicar_por_escalar(valores:list[float],valor: float):
    a = np.array(valores) 
    return (a * valor).tolist()
