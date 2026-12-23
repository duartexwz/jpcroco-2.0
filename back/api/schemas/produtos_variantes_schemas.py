"""Cria o schema das variantes de cada produto"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class ProtudosVariantesSchema(BaseModel):
    """Cria o schema de cadastro das variantes de um produto"""

    produto_id: int
    cor: str
    tamanho: str
    stock: str
    preco_override: Decimal
    sku: str
    ativo: bool


class ProdutosVariantesResponseSchema(BaseModel):
    """Cria a resposta da api devolvendo o produto cadastrado"""

    id: int
    produto_id: int
    cor: str
    tamanho: str
    stock: str
    preco_override: Decimal
    sku: str
    ativo: bool
    created_at: datetime
    updated_at: datetime


class ProdutosVariantesList(ProdutosVariantesResponseSchema):
    """Cria a lista de todas as variantes cadastradas"""

    produtos_variantes: list[ProdutosVariantesResponseSchema]


class ProdutosVariantesUpdateSchema(BaseModel):
    """Cria o schema de atualização das variantes com dados opcionais"""

    produto_id: Optional[int]
    cor: Optional[str]
    tamanho: Optional[str]
    stock: Optional[str]
    preco_override: Decimal
    sku: Optional[str]
    ativo: Optional[bool]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class ProdutosVariantesFilter(BaseModel):
    """Cria o schema de filtragem por parametros das variantes"""

    produto_id: Optional[int]
    cor: Optional[str]
    tamanho: Optional[str]
    stock: Optional[str]
    preco_override: Decimal
    sku: Optional[str]
    ativo: Optional[bool]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
