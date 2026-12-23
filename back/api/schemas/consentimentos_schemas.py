"""Schema da tabela de consentimentos"""

from datetime import datetime

from pydantic import BaseModel


class ConsentimentosSchema(BaseModel):
    """Cria o schema de aceite do termo de consentimento do site"""

    usuario_id: int
    tipo: str
    versao_termo: str
    aceito: bool
    ip_origem: str
    created_at: datetime


class ConsentimentosResponseSchema(BaseModel):
    """Cria o modelo json de resposta do consentimento"""

    id: int
    usuario_id: int
    tipo: str
    versao_termo: str
    aceito: bool
    ip_origem: str
    created_at: datetime
