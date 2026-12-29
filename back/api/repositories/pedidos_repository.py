"""Mapa da tabela de pedidos"""

from asyncpg import Connection

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class PedidosRepository(QueryRepository):
    """ "Monta a tabela de pedidos"""

    tabela = "pedidos"
    campos = [
        "id",
        "usuario_id",
        "endereco_id",
        "cumpo_id",
        "status",
        "tipo_entrega",
        "subtotal",
        "valor_desconto",
        "valor_frete",
        "valor_total",
        "codigo_rastreio",
        "created_at",
        "updated_at",
    ]

    mapa_filtros = {
        "usuario_id": Operador.IGUAL,
        "status": Operador.IGUAL,
        "tipo_entrega": Operador.IGUAL,
        "codigo_rastreio": Operador.ILIKE,
    }

    async def buscar_com_cliente(self, db: Connection, pedido_id: int) -> list[dict]:
        """Monta a função de buscar o pedido do cliente"""

        return await self.buscar_com_join(
            db=db,
            joins=[
                ("usuarios u", "u.id = pedidos.usuario_id"),
                ("enderecos e", "e.id = pedidos.endereco_id"),
            ],
            campos_select=[
                "pedidos.id",
                "pedidos.status",
                "pedidos.tipo_entrega",
                "pedidos.valor_total",
                "u.nome_completo",
                "u.email",
                "e.cep",
                "e.cidade",
                "e.uf",
            ],
            filtros={"pedidos.id": pedido_id},
        )
