"""Shemas de validação de dados da tabela de usuários."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

from api.schemas.enums import RoleUsuario


class UserSchema(BaseModel):
    """Schemas de dados a serem enviados no cadastro de usuários."""

    email: EmailStr
    password_hash: str
    role: RoleUsuario
    nome_completo: str
    telefone: str
    cpf: str
    ativo: bool


class UserResponseSchema(BaseModel):
    """Schema de resposta da api, ocultando dados sensives como a senha do usuário."""

    id: int
    email: EmailStr
    role: RoleUsuario
    nome_completo: str
    telefone: str
    cpf: str
    ativo: bool
    created_at: datetime
    updated_at: datetime


class UserList(UserResponseSchema):
    """Schema com a lista de todos os usuários cadastrados."""

    users: list[UserResponseSchema]


class UserUpdateSchema(BaseModel):
    """Schema de atualização da tabela de usuários com dados opcionais"""

    email: Optional[EmailStr]
    role: Optional[RoleUsuario]
    nome_completo: Optional[str]
    telefone: Optional[str]
    cpf: Optional[str]
    ativo: Optional[bool]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class UserFilter(BaseModel):
    """Cria o schemas dos parametros de filtragem de dados do usuário."""

    email: Optional[EmailStr]
    role: Optional[RoleUsuario]
    nome_completo: Optional[str]
    telefone: Optional[str]
    cpf: Optional[str]
    ativo: Optional[bool]
    offset: Optional[int] | None = 0
    limit: Optional[int] | None = 10
