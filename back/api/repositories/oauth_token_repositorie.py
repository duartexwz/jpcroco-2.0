"""Cria o mapeamento de cada tabela do banco de dados"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class OauthTokenRepository(QueryRepository):
    """Monta a tabela de tokens"""

    tabela = "oauth_tokens"
    campos = [
        "id",
        "provedor",
        "access_token",
        "refresh_token",
        "expiires_at",
        "updated_at",
    ]

    mapa_filtros = {"provedor": Operador.IGUAL}

    async def buscar_por_provedor(self, db: Connection, provedor: str) -> dict | None:
        """Cria a função de busca por provedor"""
        return await self.buscar_por_campo(db, "provedor", provedor)
