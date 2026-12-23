"""Cria o schema de avaliações de cada produto"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AvaliacoesSchema(BaseModel):
    """Cria o schema de cadastro de uma nova avaliação"""

    produto_id: int
    usuario_id: int
    pedido_id: int
    nota: int
    comentario: str
    foto_url: str
    aprovado: bool


class AvaliacoesResponseSchema(BaseModel):
    """Cria o schema de resposta às avaliações do produto"""

    id: int
    produto_id: int
    usuario_id: int
    pedido_id: int
    nota: int
    comentario: str
    foto_url: str
    aprovado: bool
    created_at: datetime


class AvaliacoesList(AvaliacoesResponseSchema):
    """Cria a lista completa de avaliações de um produto"""

    avaliacoes: list[AvaliacoesResponseSchema]


class AvaliacoesFilter(BaseModel):
    """Cria o schema de busca das avaliações"""

    produto_id: Optional[int]
    usuario_id: Optional[int]
    pedido_id: Optional[int]
    nota: Optional[int]
    comentario: Optional[str]
    foto_url: Optional[str]
    aprovado: Optional[bool]
