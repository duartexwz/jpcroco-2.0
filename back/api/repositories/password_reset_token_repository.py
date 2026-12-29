"""Mapa da tabela de reset tokens"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class PasswordResetTokenRepository(QueryRepository):
    """Monta a tabela de password_reset_token"""

    tabela = "password_reset_tokens"
    campos = [
        "id",
        "usuario_id",
        "token_hash",
        "expires_at",
        "used_at",
        "created_at",
    ]

    mapa_filtros = {"usuario_id": Operador.IGUAL}

    async def buscar_por_usuario(self, db: Connection, usuario_id: int) -> dict | None:
        """Monta a função de buscar por usuário"""

        return await self.buscar_por_campo(db, "usuario_id", usuario_id)
