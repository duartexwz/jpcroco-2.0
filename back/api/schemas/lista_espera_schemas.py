"""Cria o schema da lista de espera dos clientes"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


class ListaEsperaSchema(BaseModel):
    """Cria o schema de cadastro da lista de espera"""

    variante_id: int
    email: EmailStr
    whatsapp: str
    notificado_em: datetime


class ListaEsperaResponseSchema(BaseModel):
    """Cria o schema de resposta da lista de espera criada"""

    id: int
    variante_id: int
    email: EmailStr
    whatsapp: str
    notificado_em: datetime
    created_at: datetime


class ListaEsperaList(ListaEsperaResponseSchema):
    """Cria a lista completa com todas os clientes na lista de espera"""

    lista_espera: list[ListaEsperaResponseSchema]


class ListaEsperaFilter(BaseModel):
    """Cria o schema de busca da lista de espera"""

    variante_id: Optional[int]
    email: Optional[EmailStr]
    whatsapp: Optional[str]
    notificado_em: Optional[datetime]
    created_at: Optional[datetime]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
