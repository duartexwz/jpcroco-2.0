"""Schema de cadastro das imagens do produto e suas variantes"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ProdutoImagensSchema(BaseModel):
    """Cria o schema de cadastro da imagem"""

    produto_id: int
    url: str
    is_capa: bool
    ordem: int


class ProdutoImagensResponseSchema(BaseModel):
    """Cria o schema de resposta a imagem cadastrada"""

    id: int
    produto_id: int
    url: str
    is_capa: bool
    ordem: int
    created_at: datetime


class ProdutoImagensList(ProdutoImagensResponseSchema):
    """Cria a lista de imagens cadastradas"""

    produto_imagens: list[ProdutoImagensResponseSchema]


class ProdutoImagensUpdateSchema(BaseModel):
    """Cria o schema de atualização da imagem de um produto"""

    produto_id: Optional[int]
    url: Optional[str]
    is_capa: Optional[bool]
    ordem: Optional[int]


class ProdutoImagensFilter(BaseModel):
    """Cria o schema de busca de imagens com parâmetros"""

    produto_id: Optional[int]
    url: Optional[str]
    is_capa: Optional[bool]
    ordem: Optional[int]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
