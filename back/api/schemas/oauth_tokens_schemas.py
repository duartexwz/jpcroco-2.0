"""Schema  dos tokens oauth2"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class OauthTokensSchema(BaseModel):
    """Cria o schema de cadastro de um token"""

    provedor: str
    access_token: str
    refresh_token: Optional[str]
    expires_at: datetime


class OauthTokensResponseSchema(BaseModel):
    """Cria o schema de resposta do token criado"""

    id: int
    provedor: str
    expires_at: datetime


class OauthTokensUpdateSchema(BaseModel):
    """Cria o schema de atualização do token"""

    provedor: Optional[str]
    access_token: Optional[str]
    refresh_token: Optional[str]
    expires_at: Optional[datetime]
