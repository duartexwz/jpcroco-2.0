"""Mapa da tabela de produtos"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ProdutosRepository(QueryRepository):
    """Monta a tabela de produtos"""

    tabela = "produtos"
    campos = [
        "id",
        "categoria_id",
        "nome",
        "slug",
        "descricao",
        "cor_principal",
        "preco_base",
        "preco_promocional",
        "peso_gramas",
        "altura_cm",
        "comprimento_cmdestaque",
        "ativo",
    ]

    mapa_filtros = {
        "categoria_id": Operador.IGUAL,
        "nome": Operador.ILIKE,
        "slug": Operador.ILIKE,
    }
