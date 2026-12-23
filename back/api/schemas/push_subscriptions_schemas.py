"""Cria o schema de notificação do site que será enviada para o cliente"""

from datetime import datetime

from pydantic import BaseModel


class PushSubscriptionSchema(BaseModel):
    """Schema de envio do push ao banco de dados"""

    usuario_id: int
    endpoint: str
    p256dh: str
    auth: str
    created_at: datetime


class PushSubscriptionResponseSchema(BaseModel):
    """Schema de resposta do push salvo no banco de dados"""

    id: int
    usuario_id: int
    endpoint: str
    p256dh: str
    auth: str
    created_at: datetime


class PushSubscriptionList(PushSubscriptionResponseSchema):
    """Cria a lista dos pushs cadastrados no banco de dados"""

    pushs: list[PushSubscriptionResponseSchema]
