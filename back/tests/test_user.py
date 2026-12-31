"""Arquivo de testes de /api/services/usuarios_services.py"""

from http import HTTPStatus
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi import HTTPException

from api.schemas.enums import RoleUsuario
from api.services.user_services import UsuarioService

pytestmark = pytest.mark.asyncio


@pytest.fixture
def service():
    """Monta o serviço de usuários para os testes"""

    svc = UsuarioService()
    svc.usuario_repository = AsyncMock()
    svc.auditoria_service = AsyncMock()

    return svc


@pytest.fixture
def mock_db():
    """Retorna o banco de dados mocado"""

    return AsyncMock()


@pytest.fixture
def usuario_admin():
    """Cria o usuário administrador"""
    user = MagicMock()
    user.id = 1
    user.role = RoleUsuario.ADMIN.value
    return user


@pytest.fixture
def usuario_cliente():
    """Cria o usuário cliente"""
    user = MagicMock()
    user.id = 2
    user.role = RoleUsuario.CLIENTE.value

    return user


def _usuario_schema(**overrides):
    """Monta o schema de usuários para teste"""
    dados = {
        "email": "fulano@gmail.com",
        "password_hash": "Senha@123",
        "role": "Admin",
        "nome_completo": "fulano",
        "telefone": "999999999",
        "cpf": "123456789",
        "ativo": True,
    }

    dados.update(overrides)
    u = MagicMock()
    for k, v in dados.items():
        setattr(u, k, v)
    u.model_dump = MagicMock(return_value=dict(dados))

    return u


# --- CADASTRAR USUÁRIOS ---


class TestCadastroUsuarios:
    """Monta a classe de cadastro de usuários"""

    async def test_admin_consegue_cadastrar(self, service, mock_db, usuario_admin):
        """Monta o cadastro de usuários"""
        service.usuario_repository.existe.return_value = False
        service.usuario_repository.criar.return_value = {
            "id": 1,
            "nome_completo": "Fulano",
        }

        with patch(
            "api.services.user_services.get_password_hash",
            return_value="hash_fake",
        ):
            resultado = await service.create_user(
                mock_db, usuario_admin, _usuario_schema()
            )

        assert resultado["id"] == 1

    async def test_cliente_consegue_cadastrar(self, service, mock_db, usuario_cliente):
        """Monta o cadastro de usuários a partir do cliente"""
        service.usuario_repository.existe.return_value = False
        service.usuario_repository.criar.return_value = {
            "id": 1,
            "nome_completo": "Fulano cliente",
        }

        with patch(
            "api.services.user_services.get_password_hash", return_value="hash_fake"
        ):
            resultado = await service.create_user(
                mock_db, usuario_cliente, _usuario_schema()
            )

        assert resultado["nome_completo"] == "Fulano cliente"

    @pytest.mark.parametrize(
        ("campo_duplicado", "detalhe_esperado"),
        [
            ("nome_completo", "O nome já pertence a um usuário"),
            ("email", "O email já pertence a um usuário"),
            ("cpf", "O CPF já pertence a um usuário"),
        ],
    )
    async def test_conflito_dados_duplicados(
        self, service, mock_db, usuario_admin, campo_duplicado, detalhe_esperado
    ):
        """Monta o teste de conflito ao cadastrar"""

        async def mock_existe(db, campo, valor):
            return campo == campo_duplicado

        service.usuario_repository.existe.side_effect = mock_existe

        with pytest.raises(HTTPException) as exc:
            await service.create_user(mock_db, usuario_admin, _usuario_schema())

        assert exc.value.status_code == HTTPStatus.CONFLICT
        assert exc.value.detail == detalhe_esperado

    async def test_erro_ao_cadastrar_500(self, service, mock_db, usuario_admin):
        """Monta os testes de erro 500 ao cadastrar"""

        service.usuario_repository.existe.return_value = False
        service.usuario_repository.criar.return_value = None

        with patch(
            "api.services.user_services.get_password_hash", return_value="hash_fake"
        ):
            with pytest.raises(HTTPException) as exc:
                await service.create_user(mock_db, usuario_admin, _usuario_schema())

        assert exc.value.status_code == HTTPStatus.INTERNAL_SERVER_ERROR


class TestListarUsuarios:
    """Monta a classe de testes de leitura de usuários"""

    async def test_listar_usuarios(self, service, mock_db, usuario_admin):
        """Monta o teste de leitura de usuários"""

        usuarios_esperados = [{"id": 1, "nome_completo": "Fulano"}]

        service.usuario_repository.buscar.return_value = usuarios_esperados

        filtro = MagicMock()

        resultado = await service.list_user(mock_db, filtro, usuario_admin)

        assert resultado == {"usuarios": usuarios_esperados}
        service.usuario_repository.buscar.assert_awaited_once_with(mock_db, filtro)

    @pytest.mark.parametrize(
        "detalhe_esperado", ["Ação permitida apenas para administradores"]
    )
    async def test_listar_usuarios_nao_permitido(
        self, service, mock_db, usuario_cliente, detalhe_esperado
    ):
        """Cria o teste de erro ao ler os usuários por falta de permissão"""

        usuarios_esperados = [{"id": 1, "nome_completo": "Fulano"}]

        service.usuario_repository.buscar.return_value = usuarios_esperados

        filtro = MagicMock

        with pytest.raises(HTTPException) as exc:
            await service.list_user(mock_db, filtro, usuario_cliente)

        assert exc.value.status_code == HTTPStatus.FORBIDDEN
        assert exc.value.detail == detalhe_esperado

    async def test_listar_usuarios_404(self, service, mock_db, usuario_admin):
        """Monrta o teste de 404 ao buscar usuários"""

        service.usuario_repository.existe.return_value = False
        service.usuario_repository.buscar.return_value = None

        filtro = MagicMock()

        with pytest.raises(HTTPException) as exc:
            await service.list_user(mock_db, filtro, usuario_admin)

        assert exc.value.status_code == HTTPStatus.NOT_FOUND


class TestAtualizarUsuarios:
    """Monta a classe de testes do usuário"""

    async def test_atualizar_proprio_usuario(self, service, mock_db, usuario_cliente):
        """Monta o teste de atualiar usuário com conta de cliente"""

        service.usuario_repository.buscar_por_id.return_value == {
            "id": usuario_cliente.id
        }
        service.usuario_repository.atualizar.return_value = {
            "id": usuario_cliente.id,
            "nome_completo": "Fulano Atualizado",
        }

        usuario = MagicMock()

        usuario_id = usuario_cliente.id
        usuario.email = None
        usuario.telefone = None
        usuario.cpf = None
        usuario.ativo = None
        usuario.role = None

        mock_request = MagicMock()

        resultado = await service.update_user(
            mock_db, usuario_id, usuario, usuario_cliente, mock_request
        )

        assert resultado["nome_completo"] == "Fulano Atualizado"

    @pytest.mark.parametrize(("detalhe_esperado"), ["Nenhum campo para atualizar"])
    async def test_atualizar_sem_campos(
        self, service, mock_db, usuario_cliente, detalhe_esperado
    ):
        """Monta o teste de erro BAD_REQUEST ao atualizar sem campos"""

        service.usuario_repository.buscar_por_id.return_value = {"id": usuario_cliente.id}

        service.usuario_repository.atualizar.return_value = None

        usuario = MagicMock()
        mock_request = MagicMock()

        usuario_id = usuario_cliente.id
        usuario.nome_completo = None
        usuario.email = None
        usuario.telefone = None
        usuario.cpf = None
        usuario.ativo = None
        usuario.role = None
        usuario.model_dump.return_value = {}

        with pytest.raises(HTTPException) as exc:
            await service.update_user(
                mock_db, usuario_id, usuario, usuario_cliente, mock_request
            )

        assert exc.value.status_code == HTTPStatus.BAD_REQUEST
        assert exc.value.detail == detalhe_esperado

    @pytest.mark.parametrize("detalhe_esperado", ["Erro ao atualizar"])
    async def test_erro_500_ao_atualizar(
        self, service, mock_db, usuario_cliente, detalhe_esperado
    ):
        """Monta o teste de erro ao atualizar o usuário"""

        service.usuario_repository.buscar_por_id.return_value = usuario_cliente.id
        service.usuario_repository.atualizar.return_value = None
        service.usuario_repository.existe.return_value = False

        usuario = MagicMock()
        mock_request = MagicMock()

        usuario_id = usuario_cliente.id
        usuario.nome_completo = None
        usuario.email = None
        usuario.telefone = None
        usuario.cpf = None
        usuario.ativo = None
        usuario.role = None
        usuario.model_dump.return_value = {"nome_completo": "nome"}

        with pytest.raises(HTTPException) as exc:
            await service.update_user(
                mock_db, usuario_id, usuario, usuario_cliente, mock_request
            )

        assert exc.value.status_code == HTTPStatus.INTERNAL_SERVER_ERROR
        assert exc.value.detail == detalhe_esperado
