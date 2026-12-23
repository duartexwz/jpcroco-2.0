"""Schema dos cupons de desconto"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel

from api.schemas.enums import TipoCupomEnum


class CuponsSchema(BaseModel):
    """Cria o schema de cadastro de um novo cupom"""

    codigo: str
    tipo: TipoCupomEnum
    valor: Decimal
    valor_minimo_pedido: Decimal
    limite_usos: int
    usos_atuais: int
    valido_de: datetime
    valido_ate: datetime
    ativo: bool


class CuponsResponseSchema(BaseModel):
    """Cria o schema de resposta do cupom cadastrado"""

    id: int
    codigo: str
    tipo: TipoCupomEnum
    valor: Decimal
    valor_minimo_pedido: Decimal
    limite_usos: int
    usos_atuais: int
    valido_de: datetime
    valido_ate: datetime
    ativo: bool
    created_at: datetime
    updated_at: datetime


class CuponsList(BaseModel):
    """Cria a lista de cupons cadastrados"""

    cupons: list[CuponsResponseSchema]


class CuponsUpdateSchema(BaseModel):
    """Cria o schema de atualização dos dados de um cupom"""

    codigo: Optional[str]
    tipo: Optional[TipoCupomEnum]
    valor: Optional[Decimal]
    valor_minimo_pedido: Optional[Decimal]
    limite_usos: Optional[int]
    usos_atuais: Optional[int]
    valido_de: Optional[datetime]
    valido_ate: Optional[datetime]
    ativo: Optional[bool]


class CuponsFilter(BaseModel):
    """Cria o schema de busca dos cupons cadastrados"""

    codigo: Optional[str]
    tipo: Optional[TipoCupomEnum]
    valor: Optional[Decimal]
    valor_minimo_pedido: Optional[Decimal]
    limite_usos: Optional[int]
    usos_atuais: Optional[int]
    valido_de: Optional[datetime]
    valido_ate: Optional[datetime]
    ativo: Optional[bool]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
