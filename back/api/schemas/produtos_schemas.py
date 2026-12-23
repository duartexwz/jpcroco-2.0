"""Cria o schema de produtos a serem salvos"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class ProdutosSchema(BaseModel):
    """Cria o schema de cadastro dos produtos"""

    categoria_id: int
    nome: str
    slug: str
    descricao: str
    cor_principal: str
    preco_base: Decimal
    preco_promocional: Decimal
    peso_gramas: int
    altura_cm: Decimal
    comprimento_cm: Decimal
    destaque: bool
    ativo: bool
    created_at: datetime
    updated_at: datetime


class ProdutosResponseSchema(BaseModel):
    """Schema de resposta da api, ocultando dados sensiveis"""

    id: int
    categoria_id: int
    nome: str
    slug: str
    descricao: str
    cor_principal: str
    preco_base: Decimal
    preco_promocional: Decimal
    peso_gramas: int
    altura_cm: Decimal
    comprimento_cm: Decimal
    destaque: bool
    ativo: bool
    created_at: datetime
    updated_at: datetime


class ProdutosList(ProdutosResponseSchema):
    """Cria a lista de resposta de todos os produtos"""

    produtos: list[ProdutosResponseSchema]


class ProdutosUpdateSchema(BaseModel):
    """Cria o schema de atualização dos produtos"""

    categoria_id: Optional[int]
    nome: Optional[str]
    slug: Optional[str]
    descricao: Optional[str]
    cor_principal: Optional[str]
    preco_base: Optional[Decimal]
    preco_promocional: Optional[Decimal]
    peso_gramas: Optional[int]
    altura_cm: Optional[Decimal]
    comprimento_cm: Optional[Decimal]
    destaque: Optional[bool]
    ativo: Optional[bool]

class ProdutosFilter(BaseModel):
    """Cria o schema de filtragem dos produtos, para buscas e mais"""

    categoria_id: Optional[int]
    nome: Optional[str]
    slug: Optional[str]
    descricao: Optional[str]
    cor_principal: Optional[str]
    preco_base: Optional[Decimal]
    preco_promocional: Optional[Decimal]
    peso_gramas: Optional[int]
    altura_cm: Optional[Decimal]
    comprimento_cm: Optional[Decimal]
    destaque: Optional[bool]
    ativo: Optional[bool]