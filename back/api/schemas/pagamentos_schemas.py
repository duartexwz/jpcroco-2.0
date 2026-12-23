"""Schema de pagamentos"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from enums import StatusPagamentoEnum
from pydantic import BaseModel


class PagamentosSchema(BaseModel):
    """Cria o schema de cadastro de um pagamento"""

    pedido_id: int
    mp_payment_id: str
    metodo: str
    status_mp: StatusPagamentoEnum
    valor: Decimal
    qr_code_pix: str
    qr_code_base64: str
    payload_webhook: str


class PagamentosResponseSchema(BaseModel):
    """Cria o schema de resposta do pagamento cadastrado"""

    id: int
    pedido_id: int
    mp_payment_id: str
    metodo: str
    status_mp: StatusPagamentoEnum
    valor: Decimal
    qr_code_pix: str
    qr_code_base64: str
    payload_webhook: str
    created_at: datetime
    updated_at: datetime


class PagamentosList(PagamentosResponseSchema):
    """Cria o schema da lista de pagamentos cadastrados"""

    pagamentos: list[PagamentosResponseSchema]


class PagamentosUpdateSchema(BaseModel):
    """Cria o schema de atualização do pagamento com dados opcionais"""

    pedido_id: Optional[int]
    mp_payment_id: Optional[str]
    metodo: Optional[str]
    status_mp: Optional[StatusPagamentoEnum]
    valor: Optional[Decimal]
    qr_code_pix: Optional[str]
    qr_code_base64: Optional[str]
    payload_webhook: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class PagamentosFilter(BaseModel):
    """Cria o schema de filtro de busca dos pagamentos"""

    pedido_id: Optional[int]
    mp_payment_id: Optional[str]
    metodo: Optional[str]
    status_mp: Optional[StatusPagamentoEnum]
    valor: Optional[Decimal]
    qr_code_pix: Optional[str]
    qr_code_base64: Optional[str]
    payload_webhook: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
