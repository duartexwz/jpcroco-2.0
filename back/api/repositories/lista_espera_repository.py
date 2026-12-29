"""Cria o mapa da tabela de lista de esperas dos produtos"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ListaEsperaRepository(QueryRepository):
    """Monta a tabela de lista de espera de um produto"""

    tabela = "lista_espera"
    campos = ["variante_id", "email", "whatsapp", "notificado_em"]

    mapa_filtros = {
        "email": Operador.ILIKE,
    }

    async def bucar_por_email(self, db: Connection, email: str) -> dict | None:
        """Cria a função de buscar um usuário
        na lista de espera pelo email
        """

        return await self.buscar_por_campo(db, "email", email)
