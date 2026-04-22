# API de Estatísticas

API REST desenvolvida com FastAPI para cálculos estatísticos e operações com vetores.

## Tecnologias

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- NumPy

## Instalação

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd projeto_estatistica_api

# Crie e ative o ambiente virtual
python -m venv .venv
.venv\Scripts\activate  # Windows

# Instale as dependências
pip install fastapi uvicorn pydantic numpy
```

## Executando

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://localhost:8000/api/v1`.

Documentação interativa: `http://localhost:8000/docs`

## Estrutura do Projeto

## Endpoints

### Geral
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/v1/` | Health check |

### Estatísticas
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/v1/estatisticas/resumo` | Resumo estatístico completo |
| POST | `/api/v1/estatisticas/media` | Média |
| POST | `/api/v1/estatisticas/mediana` | Mediana |
| POST | `/api/v1/estatisticas/desvio-padrao` | Desvio padrão |

### Vetores
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/v1/vetores/distancia` | Distância euclidiana entre dois vetores |
| POST | `/api/v1/vetores/escalar/{valor}` | Multiplicação de vetor por escalar |

## Exemplos de Uso

### Resumo Estatístico
```http
POST http://localhost:8000/api/v1/estatisticas/resumo
Content-Type: application/json

{
    "valores": [8.0, 10.0, 7.5, 9.0, 6.5]
}
```

### Distância Euclidiana
```http
POST http://localhost:8000/api/v1/vetores/distancia
Content-Type: application/json

{
    "vetor_a": [1.0, 2.0, 3.0],
    "vetor_b": [4.0, 5.0, 6.0]
}
```

### Multiplicação por Escalar
```http
POST http://localhost:8000/api/v1/vetores/escalar/2
Content-Type: application/json

{
    "valores": [1.0, 2.0, 3.0]
}
```

## Validações

- Lista de valores deve ter pelo menos 2 elementos
- Lista de valores não pode ter todos os elementos iguais
- Os dois vetores devem ter o mesmo tamanho
- Campos obrigatórios retornam `422` se ausentes ou com tipo incorreto
- Lista com menos de 2 valores retorna `400`

## Códigos de Resposta

| Código | Significado |
|--------|-------------|
| 200 | Sucesso |
| 400 | Dados válidos em formato, mas inválidos em lógica |
| 422 | Falha na validação do schema |
| 500 | Erro inesperado no servidor |