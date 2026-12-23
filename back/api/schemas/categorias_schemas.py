"""Schema das categorias dos produtos"""

from typing import Any, Optional

from pydantic import BaseModel


class CategoriasSchema(BaseModel):
    """Cria o schema de cadastro de uma categoria"""

    nome: str
    slug: str
    guia_medidas_json: dict[str, Any] = {}
    ativo: bool


class CategoriasResponseSchema(BaseModel):
    """Cria o schema de resposta da categoria criada"""

    id: int
    nome: str
    slug: str
    guia_medidas_json: dict[str, Any] = {}
    ativo: bool


class CategoriasList(CategoriasResponseSchema):
    """Cria o schema com a lista de todas as categorias"""

    categorias: list[CategoriasResponseSchema]


class CategoriasUpdateSchema(BaseModel):
    """Cria o schema de atualização de uma categoria"""

    nome: Optional[str]
    slug: Optional[str]
    guia_medidas_json: Optional[dict[str, Any]] = {}
    ativo: Optional[bool]


class CategoriasFilter(BaseModel):
    """Cria o schema de busca das categorias criadas"""

    nome: Optional[str]
    slug: Optional[str]
    guia_medidas_json: Optional[dict[str, Any]] = {}
    ativo: Optional[bool]
    offset: Optional[int] = 0
    limit: Optional[int] = 10
