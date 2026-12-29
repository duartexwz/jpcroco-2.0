"""Monta o mapa da tabela de categorias"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class CategoriasRepository(QueryRepository):
    """Monta a tabela das categorias dos produtos"""

    tabela = "categorias"
    campos = [
        "id",
        "nome",
        "slug",
        "guia_medidas_json",
        "ativo",
        "created_at",
        "updated_at",
    ]

    mapa_filtros = {
        "nome": Operador.ILIKE,
        "slug": Operador.IGUAL,
        "ativo": Operador.IGUAL,
    }

    async def buscar_por_slug(self, db: Connection, slug: str) -> dict | None:
        """Monta a função de buscar por slug"""

        return await self.buscar_por_campo(db, "slug", slug)
