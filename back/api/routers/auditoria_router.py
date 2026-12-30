"""Monta as rotas do crud de auditoria"""

from http import HTTPStatus
from typing import Annotated

from asyncpg import Connection
from fastapi import APIRouter, Depends, Request

from api.database import get_db
from api.schemas.audit_logs_schemas import (
    AuditoriaList,
    AuditoriaResponseSchema,
)
from api.schemas.global_schemas import UsuarioLogado
from api.security import get_current_user
from api.services.auditoria_service import AuditoriaService

TDatabase = Annotated[Connection, Depends(get_db)]
TSession = Annotated[UsuarioLogado, Depends(get_current_user)]


class AuditoriaRouter:
    """Cria a classe das rotas de auditoria"""

    def __init__(self):
        self.auditoria_service = AuditoriaService()
        self.router = APIRouter(prefix="/logs", tags=["logs"])
        self._register_routes()

    def _register_routes(self) -> None:
        (
            self.router.add_api_route(
                path="/create_log",
                endpoint=self.create_log,
                methods=["POST"],
                response_model=AuditoriaResponseSchema,
                status_code=HTTPStatus.CREATED,
            )
        )
        self.router.add_api_route(
            path="/list_logs",
            endpoint=self.list_logs,
            methods=["GET"],
            response_model=AuditoriaList,
            status_code=HTTPStatus.OK,
        )

    async def create_log(  # noqa: PLR0913, PLR0917
        self,
        db: TDatabase,
        usuario_id: int,
        acao: str,
        entidade: str,
        request: Request,
    ) -> dict:
        """Monta a rota de criar auditoria"""
        return await self.auditoria_service.registrar(
            db=db, request=request, usuario_id=usuario_id, acao=acao, entidade=entidade
        )

    async def list_logs(
        self,
        db: TDatabase,
        current_user: TSession,
    ) -> dict:
        """Monta a rota de listar os logs"""
        return await self.auditoria_service.listar_logs(db=db, current_user=current_user)
