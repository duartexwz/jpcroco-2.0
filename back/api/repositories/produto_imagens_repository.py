"""Mapa da tabela de produto imagens"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ProdutoImagensRepository(QueryRepository):
    """Monta a tabela de produto imagens"""

    tabela = "produto_imagens"
    campos = ["id", "produto_id", "url", "is_capa", "ordem"]

    mapa_filtros = {"produto_id": Operador.IGUAL, "url": Operador.ILIKE}
