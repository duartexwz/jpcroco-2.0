"""Cria o mapa da tabela de cumpons"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class CuponsRepository(QueryRepository):
    """Monta a tabela de cupons"""

    tabela = "cupons"
    campos = [
        "id",
        "codigo",
        "tipo",
        "valor",
        "valor_minimo_pedido",
        "limite_usos",
        "usos_atuais",
        "valido_de",
        "valido_ate",
        "ativo",
        "created_at",
        "updated_at",
    ]

    mapa_filtros = {
        "codigo": Operador.ILIKE,
        "tipo": Operador.IGUAL,
        "ativo": Operador.IGUAL,
    }

    async def buscar_por_codigo(self, db: Connection, codigo: str) -> dict | None:
        """Cria a função de busca por código do cupom"""
        return await self.buscar_por_campo(db, "codigo", codigo)
