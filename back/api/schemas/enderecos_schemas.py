"""Schemas de cadastro, leitura e atualização de endereços do cliente"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class EnderecoSchema(BaseModel):
    """Schema de cadastro de endereço do cliente"""

    usuario_id: int
    apelido: str
    cep: str
    logadouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    uf: str
    is_padrao: bool
    created_at: datetime
    updated_at: datetime


class EnderecoResponseSchema(BaseModel):
    """Schema de cadastro de endereço do cliente"""

    id: int
    usuario_id: int
    apelido: str
    cep: str
    logadouro: str
    numero: str
    complemento: str
    bairro: str
    cidade: str
    uf: str
    is_padrao: bool
    created_at: datetime
    updated_at: datetime


class EnderecosList(EnderecoResponseSchema):
    """Lista de todos os endereços cadastrados pelo cliente"""

    enderecos: list[EnderecoResponseSchema]


class EnderecoUpdateSchema(BaseModel):
    """Atualiza o endereço selecionado pelo cliente"""

    apelido: Optional[str]
    cep: Optional[str]
    logadouro: Optional[str]
    numero: Optional[str]
    complemento: Optional[str]
    bairro: Optional[str]
    cidade: Optional[str]
    uf: Optional[str]
    is_padrao: Optional[bool]
