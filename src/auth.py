import os
from jose import jwt,JWTError
from fastapi.security import APIKeyHeader,HTTPBearer,HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException,Security
from datetime import datetime, timedelta, timezone


API_KEY = os.getenv("API_KEY")

bearer_scheme = HTTPBearer()
api_key_header = APIKeyHeader(name="X-API-Key")

def verificar_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="API Key inválida")
    return api_key

SECRET_KEY = os.environ["JWT_SECRET_KEY"]
ALGORITHM = os.environ.get("JWT_ALGORITHM", "HS256")
def criar_token(dados: dict, expira_em: int = 30):
    payload = dados.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(
    minutes=expira_em
)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verificar_token(
credentials: HTTPAuthorizationCredentials = Security(bearer_scheme)):
    try:
        payload = jwt.decode(
        credentials.credentials, SECRET_KEY,
        algorithms=[ALGORITHM]
    )
    except JWTError:
        raise HTTPException(status_code=401,detail="Token inválido ou expirado")
    return payload

def exigir_role(role_necessaria: str):
    def verificar(
    usuario: dict = Depends(verificar_token)
    ):
        if usuario.get("role") != role_necessaria:
            raise HTTPException(
                status_code=403,
                detail="Acesso negado para este papel"
            )
        return usuario
    return verificar