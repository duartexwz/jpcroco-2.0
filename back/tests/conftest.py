# pylint: disable=redefined-outer-name
"""Monta as fixtures de testes para serem reutilizadas"""

from collections.abc import AsyncGenerator
from unittest.mock import AsyncMock

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from api.app import app
from api.database import get_db
from api.schemas.global_schemas import UsuarioLogado
from api.security import get_current_user, get_optional_current_user


@pytest.fixture
def mock_db() -> AsyncMock:
    """Simula a conexão do asyncpg para testes unitários"""
    conn = AsyncMock()
    return conn


@pytest.fixture
def fake_user() -> UsuarioLogado:
    """Usuario logado padrão para rotas protegidas."""

    return UsuarioLogado(
        id=1,
        nome_completo="Usuario teste",
        email="teste@jpcroco.com",
        password_hash="Mk@1280",
        role="admin",
        telefone="61984092729",
        cpf="71207195138",
        ativo=True,
    )


@pytest_asyncio.fixture
async def client(
    mock_db: AsyncMock, fake_user: UsuarioLogado
) -> AsyncGenerator[AsyncClient]:
    """Cliente autenticado (com get_current_user e get_db sobrescritos)"""

    async def override_get_db():
        yield mock_db

    async def override_get_current_user():
        return fake_user

    async def override_get_optional_current_user():
        return fake_user

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = override_get_current_user
    app.dependency_overrides[get_optional_current_user] = (
        override_get_optional_current_user
    )

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def unauthenticated_client(mock_db: AsyncMock) -> AsyncGenerator[AsyncClient]:
    """Cliente sem usuário logado (para testar o autocadastro e 401)"""

    async def override_get_db():
        return mock_db

    async def override_get_optional_current_user():
        return None

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_optional_current_user] = (
        override_get_optional_current_user
    )

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
