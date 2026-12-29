"""Monta o mapa da tabela de auditoria dos logs"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class AudithRepository(QueryRepository):
    """Monta a tabela de auditorias"""

    tabela = "audit_logs"
    campos = ["id", "usuario_id", "acao", "entidate", "detalhes_json", "ip_origem"]

    mapa_filtros = {
        "acao": Operador.ILIKE,
        "entidade": Operador.ILIKE,
        "usuario_id": Operador.IGUAL,
    }
