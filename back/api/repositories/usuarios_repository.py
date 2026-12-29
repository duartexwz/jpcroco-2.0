"""Cria o mapa da tabela de usuários"""

from api.repositories.sql_query import QueryRepository
from api.schemas.enums import Operador


class UsuariosRepository(QueryRepository):
    """Monta a tabela de usuarios para consultas e querys"""

    tabela = "usuarios"
    campos = [
        "id",
        "email",
        "password_hash",
        "role",
        "nome_completo",
        "cpf",
        "ativo",
    ]

    mapa_filtros = {
        "email": Operador.ILIKE,
        "role": Operador.IGUAL,
        "nome_completo": Operador.ILIKE,
        "cpf": Operador.IGUAL,
        "ativo": Operador.ILIKE,
    }
