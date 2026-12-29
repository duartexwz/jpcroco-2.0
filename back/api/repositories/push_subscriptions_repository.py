"""Mapa da tabela de push subscriptions"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class PushSubscriptionsRepository(QueryRepository):
    """Monta a tabela de push subscriptions"""

    tabela = "push_subscriptions"
    campos = ["id", "usuario_id", "endpoint", "p256dh", "auth"]

    mapa_filtros = {"usuario_id": Operador.IGUAL}
