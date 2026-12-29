"""Cria os schemas globais usados em todo o projeto"""

from pydantic import BaseModel, EmailStr


class PaginationModel(BaseModel):
    """Cria o schema de paginação"""

    offset: int = 0
    limit: int = 10


class UsuarioLogado(BaseModel):
    """Cria o schema do usuário logado na sessão"""

    nome: str
    email: EmailStr
