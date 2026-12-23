"""Cria o schema de pedidos da api"""

from datetime import datetime
from decimal import Decimal
from typing import Any, Optional

from pydantic import BaseModel

from api.schemas.enums import StatusPedidoEnum, TipoEntregaEnum


class PedidosSchema(BaseModel):
    """Cria o schema de envio dos pedidos ao banco de dados"""

    id_pedido: int
    usuario_id: int
    cupom_id: int
    status: StatusPedidoEnum
    subtotal: Decimal
    valor_frete: Decimal
    valor_desconto: Decimal
    valor_total: Decimal
    cep_destino: str
    endereco_snapshot: dict[str, Any] = {}
    entrega_tipo: TipoEntregaEnum
    transportadora: str
    codigo_rastreio: str
    etiqueta_me_id: str
    etiqueta_url: str
    uber_delivery_id: str
    uber_tracking_url: str
    codigo_retirada: str
    janela_retirada: str
    motorista_info: str
    recuperacao_notificada_em: datetime
    created_at: datetime
    updated_ad: datetime


class PedidosResponseSchema(BaseModel):
    """Cria o schema de resposta dos pedidos da api"""

    id: int
    id_pedido: int
    usuario_id: int
    cupom_id: int
    status: StatusPedidoEnum
    subtotal: Decimal
    valor_frete: Decimal
    valor_desconto: Decimal
    valor_total: Decimal
    cep_destino: str
    endereco_snapshot: dict[str, Any] = {}
    entrega_tipo: TipoEntregaEnum
    transportadora: str
    codigo_rastreio: str
    etiqueta_me_id: str
    etiqueta_url: str
    uber_delivery_id: str
    uber_tracking_url: str
    codigo_retirada: str
    janela_retirada: str
    motorista_info: str
    recuperacao_notificada_em: datetime
    created_at: datetime
    updated_ad: datetime


class PedidosList(PedidosResponseSchema):
    """Cria o schema de listagem dos pedidos"""

    pedidos: list[PedidosResponseSchema]


class PedidosUpdateSchema(BaseModel):
    """Cria o schema de atualização do pedido com dados opcionais"""

    id_pedido: Optional[int]
    usuario_id: Optional[int]
    cupom_id: Optional[int]
    status: Optional[StatusPedidoEnum]
    subtotal: Optional[Decimal]
    valor_frete: Optional[Decimal]
    valor_desconto: Optional[Decimal]
    valor_total: Optional[Decimal]
    cep_destino: Optional[str]
    endereco_snapshot: Optional[dict[str, Any]] = {}
    entrega_tipo: Optional[TipoEntregaEnum]
    transportadora: Optional[str]
    codigo_rastreio: Optional[str]
    etiqueta_me_id: Optional[str]
    etiqueta_url: Optional[str]
    uber_delivery_id: Optional[str]
    uber_tracking_url: Optional[str]
    codigo_retirada: Optional[str]
    janela_retirada: Optional[str]
    motorista_info: Optional[str]
    recuperacao_notificada_em: Optional[datetime]
    created_at: Optional[datetime]
    updated_ad: Optional[datetime]


class PedidosFilter(BaseModel):
    """Cria o schema de busca dos pedidos, com parametros passados e paginação"""

    id_pedido: Optional[int]
    usuario_id: Optional[int]
    cupom_id: Optional[int]
    status: Optional[StatusPedidoEnum]
    subtotal: Optional[Decimal]
    valor_frete: Optional[Decimal]
    valor_desconto: Optional[Decimal]
    valor_total: Optional[Decimal]
    cep_destino: Optional[str]
    endereco_snapshot: Optional[dict[str, Any]] = {}
    entrega_tipo: Optional[TipoEntregaEnum]
    transportadora: Optional[str]
    codigo_rastreio: Optional[str]
    etiqueta_me_id: Optional[str]
    etiqueta_url: Optional[str]
    uber_delivery_id: Optional[str]
    uber_tracking_url: Optional[str]
    codigo_retirada: Optional[str]
    janela_retirada: Optional[str]
    motorista_info: Optional[str]
    recuperacao_notificada_em: Optional[datetime]
    created_at: Optional[datetime]
    updated_ad: Optional[datetime]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
