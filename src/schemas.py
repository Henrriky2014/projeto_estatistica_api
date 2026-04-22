from pydantic import BaseModel , Field, field_validator,model_validator

class ListaValores ( BaseModel ) :
    valores : list [ float ] = Field(min_length = 1,description = "Lista de valores", max_lenght = 1000, examples=[[8.0, 10.0, 7.5, 9.0, 6.5]])
    @field_validator("valores")
    @classmethod
    def valores_diferentes(cls,v):
        if (len(set(v))  == 1):
            raise ValueError("A lista tem que ter valores diferentes!")
        return v

class DoisVetores ( BaseModel ) :
    vetor_a : list [ float ] = Field(min_length = 1,max_length=1000,description = "Vetor a", examples=[[1.0, 2.0, 3.0]])
    vetor_b : list [ float ] = Field(min_length = 1,max_length=1000,description = "Vetor b", examples=[[4.0, 5.0, 6.0]])
    @model_validator(mode="after")
    def vetores_mesmo_tamanho(self):
        if len(self.vetor_a) != len(self.vetor_b):
            raise ValueError("vetor_a e vetor_b precisam ter o mesmo tamanho.")
        return self

class ResumoEstatistico ( BaseModel ) :
    media : float = Field(description = "Média")
    mediana : float = Field(description = "Mediana")
    minimo : float = Field(description = "Mínimo")
    maximo : float = Field(description = "Máximo")
    amplitude : float = Field(ge = 0,description = "Amplitude")
    variancia : float = Field(ge = 0,description = "Variancia")
    desvio_padrao : float = Field(ge = 0,description = "Desvio Padrão")