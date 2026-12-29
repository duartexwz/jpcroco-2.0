"""Cria o mapa da tabela de endereços"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class EnderecosRepository(QueryRepository):
    """Monta a tabela de endereços"""

    tabela = "enderecos"
    campos = [
        "id",
        "usuario_id",
        "apelido",
        "cep",
        "logadouro",
        "numero",
        "complemento",
        "bairro",
        "cidade",
        "uf",
        "is_padrao",
        "created_at",
        "updated_at",
    ]

    mapa_filtros = {"apelido": Operador.ILIKE}

    async def buscar_por_apelido(self, db: Connection, apelido: str) -> dict | None:
        """Monta a função de buscar por apelido"""

        return await self.buscar_por_campo(db, "apelido", apelido)
