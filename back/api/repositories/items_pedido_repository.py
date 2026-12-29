"""Monta o mapa da tabela de items do pedido"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ItemsPedidoRepository(QueryRepository):
    """Monta a tabela de items do pedido"""

    tabela = "items_pedido"
    campos = [
        "pedido_id",
        "variante_id",
        "nome_produto",
        "cor",
        "tamanho",
        "quantidade",
        "preco_unitario",
        "created_at",
        "updated_at",
    ]

    mapa_filtros = {
        "nome_produto": Operador.ILIKE,
    }

    async def buscar_por_nome(self, db: Connection, nome_produto: str) -> dict | None:
        """Cria a função de buscar um item por nome"""
        return await self.buscar_por_campo(db, "nome_produto", nome_produto)
