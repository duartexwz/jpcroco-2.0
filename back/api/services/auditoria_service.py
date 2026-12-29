"""Cria o serviço de registrar as auditorias do sistema"""

from http import HTTPStatus
from logging import getLogger
from typing import Annotated, Any

from asyncpg import Connection
from fastapi import Depends, HTTPException, Request

from api.database import get_db
from api.repositories.audit_logs_repository import AudithRepository
from api.schemas.audit_logs_schemas import AuditoriaResponseSchema, AuditoriaSchema
from api.schemas.enums import RoleUsuario
from api.schemas.global_schemas import UsuarioLogado

logger = getLogger(__name__)

T_Session = Annotated[Connection, Depends(get_db)]

SENSITIVE_KEYS = {
    "access_token",
    "authorization",
    "cookie",
    "csrf_token",
    "password_hash",
    "password_hash",
    "refresh_token",
    "secret",
    "senha",
    "token",
}


class AuditoriaService:
    """Serviço central para registrar e consultar auditoria do sistema"""

    def __init__(self):
        """Instancia a classe de auditoria"""
        self.auditoria_repository = AudithRepository()

    async def registrar(  # noqa: PLR0913
        self,
        db: T_Session,
        *,
        usuario_id: int,
        acao: str,
        entidade: str,
        detalhes_json: dict[str, Any] | None = None,
        request: Request | None = None,
    ) -> AuditoriaResponseSchema:
        """
        Registra a auditoria sem bloquear a operação principal
        em caso de falha
        """

        try:
            payload = AuditoriaSchema(
                usuario_id=usuario_id,
                acao=acao,
                entidade=entidade,
                detalhes_json=self._sanitize(detalhes_json) or {},
                ip_origem=self._get_ip(request),
            )

            registro = await self.auditoria_repository.criar(db, payload)
            return AuditoriaResponseSchema(**dict(registro)) if registro else None

        except Exception as exc:
            logger.warning("Falha ao registrar a auditoria %s: %s", acao, exc)
            return None

    async def listar_logs(
        self,
        db: T_Session,
        current_user: UsuarioLogado,
        limit: int = 50,
        offset: int = 0,
    ) -> dict[str, Any]:
        """Lista os logs de auditoria apenas para o admin"""

        if current_user.role != RoleUsuario.ADMIN.value:
            raise HTTPException(
                detail="A ação requer elevação", status_code=HTTPStatus.FORBIDDEN
            )

        logs, total = await self.auditoria_repository.buscar(
            db, limit=limit, offset=offset
        )

        return {
            "logs": [AuditoriaResponseSchema(**dict(log)) for log in logs],
            "total": total,
        }

    def _sanitize(self, value: Any) -> Any:
        """Remove dados sensiveis do log"""

        if value is None:
            return None

        if isinstance(value, dict):
            sanitized = {}
            for key, item in value.items():
                if any(secret in str(key).lower() for secret in SENSITIVE_KEYS):
                    sanitized[key] = "[removido]"
                else:
                    sanitized[key] = self._sanitize(item)

            return sanitized

        if isinstance(value, list):
            return [self._sanitize(item) for item in value]

        return value

    def _get_ip(self, request: Request | None = None) -> str:
        """Obtem o ip de quem realizou a ação"""

        if not request:
            return "desconhecido"

        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(","[0].strip())

        return request.client.host if request.client else "desconhecido"
