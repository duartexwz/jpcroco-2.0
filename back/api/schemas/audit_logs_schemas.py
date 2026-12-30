"""Schema de criação da auditoria da aplicação"""

from datetime import datetime
from typing import Any

from pydantic import BaseModel


class AuditoriaSchema(BaseModel):
    """Cria o schema de envio da auditoria para o banco de dados"""

    usuario_id: int
    acao: str
    entidade: str
    detalhes_json: dict[str, Any] = {}
    ip_origem: str


class AuditoriaResponseSchema(BaseModel):
    """Cria o schema de resposta da auditoria"""

    id: int
    usuario_id: int
    acao: str
    entidade: str
    detalhes_json: dict[str, Any] = {}
    ip_origem: str
    created_at: datetime


class AuditoriaList(AuditoriaResponseSchema):
    """Cria o schema de listagem dos logs"""

    logs: list[AuditoriaSchema]
