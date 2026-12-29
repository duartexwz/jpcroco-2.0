"""Mapa da tabela de variantes dos produtos"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ProdutosVariantesRepository(QueryRepository):
    """Monta a tabela de produtos variantes"""

    tabela = "produtos_variantes"
    campos = [
        "id",
        "produto_id",
        "cor",
        "tamanho",
        "stock",
        "preco_override",
        "sku",
        "ativo",
    ]

    mapa_filtros = {"sku": Operador.ILIKE}

    async def buscar_por_sku(self, db: Connection, sku: str) -> list[dict]:
        """Monta a função de buscar um produto por sku"""

        return await self.buscar_por_campo(db, "sku", sku)
