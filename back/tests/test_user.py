"""Monta o teste de usuários"""

from datetime import datetime, timezone
from http import HTTPStatus
from unittest.mock import AsyncMock

from httpx import AsyncClient


async def test_create_user(unauthenticated_client: AsyncClient, mock_db: AsyncMock):
    """Testa o autocadastro de um usuário deslogado"""

    now = datetime.now(timezone.utc)

    # Simula que os dados ainda não existam
    mock_db.fetchval.return_value = False

    # Simula o registro retornado pelo INSERT
    mock_db.fetchrow.side_effect = [
        None,
        {
            "id": 1,
            "nome_completo": "João Teste",
            "email": "joao@jpcroco.com",
            "telefone": "61999999999",
            "cpf": "12345678901",
            "role": "cliente",
            "ativo": True,
            "created_at": now,
            "updated_at": now,
        },
    ]

    payload = {
        "nome_completo": "João Teste",
        "email": "joao@jpcroco.com",
        "password_hash": "SenhaForte@123",
        "telefone": "61999999999",
        "role": "cliente",
        "cpf": "12345678901",
        "ativo": True,
    }

    response = await unauthenticated_client.post("/api/v2/usuarios/", json=payload)

    assert response.status_code == HTTPStatus.CREATED
    data = response.json()
    assert data["email"] == payload["email"]
    assert data["nome_completo"] == payload["nome_completo"]
