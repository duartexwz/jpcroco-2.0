"""Cria as regras do CRUD de usuários"""

from http import HTTPStatus
from typing import Annotated

from asyncpg import Connection
from fastapi import Depends, HTTPException, Request

from api.database import get_db
from api.repositories.usuarios_repository import UsuariosRepository
from api.schemas.enums import RoleUsuario
from api.schemas.global_schemas import UsuarioLogado
from api.schemas.user_schemas import (
    UserFilter,
    UserList,
    UserResponseSchema,
    UserSchema,
    UserUpdateSchema,
)
from api.security import (
    get_current_user,
    get_optional_current_user,
    get_password_hash,
)
from api.services.auditoria_service import AuditoriaService

TFilter = Annotated[UserFilter, Depends()]
TDatabase = Annotated[Connection, Depends(get_db)]
TSession = Annotated[UsuarioLogado, Depends(get_current_user)]
TOptionalSession = Annotated[UsuarioLogado, Depends(get_optional_current_user)]


class UsuarioService:
    """Cria a classe dos serviços CRUD de usuários"""

    def __init__(self):
        """Instânica as classes de usuario e auditoria"""
        self.usuario_repository = UsuariosRepository()
        self.auditoria_service = AuditoriaService()

    async def create_user(
        self,
        db: TDatabase,
        usuario: UserSchema,
        current_user: TOptionalSession,
        request: Request | None = None,
    ) -> UserResponseSchema:
        """Cadastra o usuário no banco de dados"""

        if await self.usuario_repository.existe(
            db, "nome_completo", usuario.nome_completo
        ):
            raise HTTPException(
                detail="O nome já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        if await self.usuario_repository.existe(db, "email", usuario.email):
            raise HTTPException(
                detail="O email já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        if await self.usuario_repository.existe(db, "cpf", usuario.cpf):
            raise HTTPException(
                detail="O CPF já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        dados = usuario.model_dump()
        dados["password_hash"] = get_password_hash(dados.pop("password_hash"))

        resultado = await self.usuario_repository.criar(db, dados)

        if resultado is None:
            raise HTTPException(
                detail="Erro ao criar o usuário",
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            )

        await self.auditoria_service.registrar(
            db=db,
            usuario_id=current_user.id if current_user else resultado.get("id"),
            acao="usuario.criado",
            entidade="usuarios",
            detalhes_json={
                "descricao": f"""
                    Usuário cadastrado: {resultado.get("nome_completo")}
                """,
                "usuario_criado_id": resultado.get("id"),
                "usuario_nome": resultado.get("nome_completo"),
                "usuario_email": resultado.get("email"),
            },
            request=request,
        )

        return dict(resultado)

    async def list_user(
        self, db: TDatabase, filtrar: TFilter, current_user: TSession
    ) -> UserList:
        """Monta a função de busca e listagem de usuários"""

        if current_user.role != RoleUsuario.ADMIN.value:
            raise HTTPException(
                detail="Ação permitida apenas para administradores",
                status_code=HTTPStatus.FORBIDDEN,
            )

        usuarios = await self.usuario_repository.buscar(db, filtrar)

        if not usuarios:
            raise HTTPException(
                detail="Nenhum usuário encontrado", status_code=HTTPStatus.NOT_FOUND
            )

        return {"usuarios": usuarios}

    async def update_user(  # noqa: PLR0913,PLR0917
        self,
        db: TDatabase,
        usuario_id: int,
        usuario: UserUpdateSchema,
        excluir_id: int,
        current_user: TSession,
        request: Request,
    ) -> UserResponseSchema:
        """Cria a função de atualizar usuário"""

        if current_user.id != usuario_id and current_user.role != RoleUsuario.ADMIN.value:
            raise HTTPException(
                detail="Você não tem permissão para atualizar este usuário",
                status_code=HTTPStatus.FORBIDDEN,
            )

        usuario_atual = await self.usuario_repository.buscar_por_id(db, usuario_id)

        if not usuario_atual:
            raise HTTPException(
                detail="Usuário não encontrado", status_code=HTTPStatus.NOT_FOUND
            )

        dados = usuario.model_dump(exclude_unset=True)

        if usuario.nome_completo in dados and await self.usuario_repository.existe(
            db, "nome_completo", usuario.nome_completo, excluir_id=excluir_id
        ):
            raise HTTPException(
                detail="O nome já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        if usuario.email in dados and await self.usuario_repository.existe(
            db, "email", usuario.email, excluir_id=excluir_id
        ):
            raise HTTPException(
                detail="o email já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        if usuario.cpf in dados and await self.usuario_repository.existe(
            db, "cpf", usuario.cpf, excluir_id=excluir_id
        ):
            raise HTTPException(
                detail="O cpf já pertence a um usuário", status_code=HTTPStatus.CONFLICT
            )

        if usuario.password in dados and dados["password_hash"]:
            dados["password_hash"] = get_password_hash(dados["password_hash"])

        if not dados:
            raise HTTPException(
                detail="Nenhum campo para atualizar", status_code=HTTPStatus.BAD_REQUEST
            )

        resultado = await self.usuario_repository.atualizar(db, excluir_id, dados)

        if resultado is None:
            raise HTTPException(
                detail="Erro ao atualizar", status_code=HTTPStatus.INTERNAL_SERVER_ERROR
            )

        await self.auditoria_service.registrar(
            db=db,
            usuario_id=current_user.id if current_user else resultado.get("id"),
            acao="usuario.atualizar",
            entidade="usuarios",
            detalhes_json={
                "usuario_atualizar_id": usuario_id,
                "usuario_email": usuario_atual.get("email"),
            },
            request=request,
        )

        return dict(resultado) if resultado else None

    async def delete_user(
        self,
        db: TDatabase,
        usuario_id: int,
        current_user: TSession,
        request: Request | None = None,
    ) -> bool:
        """Realiza um soft delete (desativação) da conta do usuário"""

        if current_user.id != usuario_id and current_user.role != RoleUsuario.ADMIN.value:
            raise HTTPException(
                detail="Você não tem permissão para atualizar este usuário",
                status_code=HTTPStatus.FORBIDDEN,
            )

        usuario_atual = await self.usuario_repository.buscar_por_id(db, usuario_id)

        if not usuario_atual:
            raise HTTPException(
                detail="Nenhum usuário encontrado", status_code=HTTPStatus.NOT_FOUND
            )

        resultado = await self.usuario_repository.atualizar(
            db, usuario_id, {"ativo": False}
        )

        if resultado is None:
            raise HTTPException(
                detail="Erro ao desativar conta",
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            )

        await self.auditoria_service.registrar(
            db=db,
            usuario_id=current_user.id if current_user else resultado.get("id"),
            acao="usuario.desativado",
            entidade="usuarios",
            detalhes_json={
                "usaurio_desativado_id": usuario_id,
                "usuario_email": usuario_atual.get("email"),
            },
            request=request,
        )

        return {"message": "Conta desativada com sucesso!"}
