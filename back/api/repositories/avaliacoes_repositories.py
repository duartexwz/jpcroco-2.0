"""Monta o mapa da tabela de avaliações"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class AvaliacoesRepository(QueryRepository):
    """Monta a tabela de avaliações"""

    tabela = "avaliacoes"
    campos = [
        "id",
        "produto_id",
        "usuario_id",
        "pedido_id",
        "nota",
        "comentario",
        "foto_url",
        "aprovado",
    ]

    mapa_filtros = {
        "produto_id": Operador.IGUAL,
        "usuario_id": Operador.IGUAL,
        "pedido_id": Operador.IGUAL,
        "nota": Operador.IGUAL,
        "comentario": Operador.ILIKE,
        "foto_url": Operador.ILIKE,
        "aprovado": Operador.IGUAL,
    }
