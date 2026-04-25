import math
from math import isclose
from src.algorithms import calculo_amp,calculo_distancia,calculo_dp,calculo_max,calculo_media,calculo_mediana,calculo_min,calculo_multiplicar_por_escalar,calculo_var
from src.schemas import DoisVetores,ListaValores,ResumoEstatistico

def test_media():
    assert isclose(calculo_media([8.0, 10.0, 7.5, 9.0, 6.5]),8.2)

def test_mediana():
    assert isclose(calculo_mediana([8.0, 10.0, 7.5, 9.0, 6.5]),8)

def test_min():
    valores = [5,6,2,3,11]
    assert isclose(calculo_min(valores),2)

def test_max():
    valores = [5,6,2,3,11]
    assert isclose(calculo_max(valores),11)

def test_amp():
    valores = [8.0, 10.0, 7.5, 9.0, 6.5]
    assert isclose(calculo_amp(valores),3.5)

def test_var():
    valores = [8.0, 10.0, 7.5, 9.0, 6.5]
    assert isclose(calculo_var(valores),1.5)

def test_dp():
    valores = [8.0, 10.0, 7.5, 9.0, 6.5]
    assert isclose(calculo_dp(valores),1.2)

def test_dist():
    vetor_1 = [1.0, 2.0, 3.0]
    vetor_2 = [4.0, 5.0, 6.0]
    assert isclose(calculo_distancia(vetor_1,vetor_2),5.2)

def test_multiplicar_por_escalar():
    valores = [8.0, 10.0, 7.5, 9.0, 6.5]
    resposta = [16.0,20.0,15.0,18.0,13.0]
    assert calculo_multiplicar_por_escalar(valores,2) == resposta