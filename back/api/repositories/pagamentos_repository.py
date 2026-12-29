"""Cria o mapa da tabela de pagamentos"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class PagamentosRepository(QueryRepository):
    """Monta a tabela de pagamentos"""

    tabela = "pagamentos"
    campos = [
        "pedido_id",
        "mp_payment_id",
        "metodo",
        "status_mp",
        "valor",
        "qr_code_pix",
        "qr_code_base64",
        "payload_webhook",
    ]

    mapa_filtros = {"mp_payment_id": Operador.IGUAL}

    async def buscar_por_pedido(self, db: Connection, mp_payment_id: int) -> dict | None:
        """Monta a função de buscar um pagamento por pedido"""

        return await self.buscar_por_campo(db, "mp_payment_id", mp_payment_id)
