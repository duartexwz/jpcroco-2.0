"""Cria o mapa da tabela de consentimentos"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class ConsentimentosRepository(QueryRepository):
    """Monta a tabela de consentimentos"""

    tabela = "consentimentos"
    campos = ["id", "usuario_id", "tipo", "versao_termo", "aceito", "ip_origem"]

    mapa_filtros = {
        "usuario_id": Operador.IGUAL,
        "tipo": Operador.ILIKE,
        "versao_termo": Operador.IGUAL,
        "aceito": Operador.IGUAL,
        "ip_origem": Operador.IGUAL,
    }
