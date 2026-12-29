"""Monta as rotas do fastapi"""

from http import HTTPStatus
from typing import Annotated

from asyncpg import Connection
from fastapi import APIRouter, Depends, Request

from api.database import get_db
from api.schemas.global_schemas import UsuarioLogado
from api.schemas.user_schemas import (
    UserFilter,
    UserList,
    UserResponseSchema,
    UserSchema,
    UserUpdateSchema,
)
from api.security import get_current_user, get_optional_current_user
from api.services.user_services import UsuarioService

TDatabase = Annotated[Connection, Depends(get_db)]
TSession = Annotated[UsuarioLogado, Depends(get_current_user)]
TOptionalSession = Annotated[UsuarioLogado, Depends(get_optional_current_user)]
TUserFilter = Annotated[UserFilter, Depends()]
usuario_service = UsuarioService()


class UserRouter:
    """Monta a classe pai das rotas de usuário"""

    def __init__(self):
        self.usuario_service = UsuarioService()
        self.router = APIRouter(prefix="/usuarios", tags=["usuarios"])
        self._register_routes()

    def _register_routes(self) -> None:
        """Registra a rota de cadastrar usuários"""
        self.router.add_api_route(
            path="/",
            endpoint=self.create_user,
            methods=["POST"],
            summary="Rota de criação de usuários",
            response_model=UserResponseSchema,
            status_code=HTTPStatus.CREATED,
        )

    async def create_user(
        self,
        db: TDatabase,
        current_user: TOptionalSession,
        usuario: UserSchema,
        request: Request,
    ) -> dict:
        """Cria a rota de cadastro do usuário"""
        return await self.usuario_service.create_user(
            db=db, current_user=current_user, usuario=usuario, request=request
        )

    def _register_routes(self) -> None:
        """Registra a rota de listar usuários"""
        self.router.add_api_route(
            path="/list",
            endpoint=self.list_user,
            methods=["GET"],
            summary="Lista todos os usuários",
            response_model=UserList,
            status_code=HTTPStatus.OK,
        )

    async def list_user(
        self, db: TDatabase, filtrar: UserFilter, current_user: TSession
    ) -> dict:
        """Cria a listagem de usuários"""
        return await self.usuario_service.list_user(
            db=db, current_user=current_user, filtrar=filtrar
        )

    def _register_routes(self) -> None:
        """Registra a rota de atualizar usuários"""
        self.router.add_api_route(
            path="/update",
            endpoint=self.update_user,
            methods=["PUT"],
            summary="Enpoint de atualizar dados do usuário",
            response_model=UserResponseSchema,
            status_code=HTTPStatus.OK,
        )

    async def update_user(  # noqa: PLR0913,PLR0917
        self,
        db: TDatabase,
        usuario_id: int,
        usuario: UserUpdateSchema,
        excluir_id: int,
        current_user: TSession,
        request: Request,
    ) -> dict:
        """Cria a atualização de usuários"""

        return await self.usuario_service.update_user(
            db=db,
            usuario_id=usuario_id,
            usuario=usuario,
            current_user=current_user,
            request=request,
            excluir_id=excluir_id,
        )

    def _register_route(self) -> None:
        """Registra a rota de deletar usuários"""
        self.router.add_api_route(
            path="/delete",
            endpoint=self.delete_user,
            methods=["DELETE"],
            response_model=UserResponseSchema,
            status_code=HTTPStatus.OK,
        )

    async def delete_user(
        self, db: TDatabase, usuario_id: int, current_user: TSession, request: Request
    ) -> None:
        """Monta o delete de usuários"""

        return await self.usuario_service.delete_user(
            db=db, usuario_id=usuario_id, current_user=current_user, request=request
        )
