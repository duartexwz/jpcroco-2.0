"""Schema dos itens do pedido escolhido pelo cliente"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class ItensPedidoSchema(BaseModel):
    """Cria o schema de cadastro de um item no pedido"""

    pedido_id: int
    variante_id: int
    nome_produto: str
    cor: str
    tamanho: str
    quantidade: int
    preco_unitario: Decimal
    created_at: datetime
    updated_at: datetime


class ItensPedidoResponsSchema(BaseModel):
    """Cria o schema de resposta do produto cadastrdo"""

    id: int
    pedido_id: int
    variante_id: int
    nome_produto: str
    cor: str
    tamanho: str
    quantidade: int
    preco_unitario: Decimal
    created_at: datetime
    updated_at: datetime


class ItensPedidoList(ItensPedidoResponsSchema):
    """Cria o schema com a lista completa dos itens do pedido"""

    itens_pedido: list[ItensPedidoResponsSchema]


class ItensPedidoUpdateSchema(BaseModel):
    """Cria o schema de atualização de um item do pedido"""

    pedido_id: Optional[int]
    variante_id: Optional[int]
    nome_produto: Optional[str]
    cor: Optional[str]
    tamanho: Optional[str]
    quantidade: Optional[int]
    preco_unitario: Optional[Decimal]


class ItensPedidoFilter(BaseModel):
    """Cria o schema de busca dos itens do pedido"""

    pedido_id: Optional[int]
    variante_id: Optional[int]
    nome_produto: Optional[str]
    cor: Optional[str]
    tamanho: Optional[str]
    quantidade: Optional[int]
    preco_unitario: Optional[Decimal]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
