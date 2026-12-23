"""Cria os schemas globais usados em todo o projeto"""

from pydantic import BaseModel



class PaginationModel(BaseModel):
    """Cria o schema de paginação"""

    offset: int = 0
    limit: int = 10