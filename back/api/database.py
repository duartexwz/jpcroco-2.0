"""
Cria a conexão com o banco de dados a partir
da url do .env
"""

from typing import AsyncGenerator

import asyncpg
from asyncpg import Connection
from fastapi import Request

from api.settings import settings


async def create_db_pool() -> asyncpg.Pool:
    """Monta o pool de conexões com o banco de dados"""
    return await asyncpg.create_pool(settings.DATABASE_URL, min_size=5)


async def close_db_pool(pool: asyncpg.Pool | None) -> None:
    """Fecha a conexão com o banco de dados"""
    if pool is not None:
        await pool.close()


async def get_db(request: Request) -> AsyncGenerator[Connection, None]:
    """Retorna a conexão com o banco de dados"""

    async with request.app.state.pool.acquire() as connection:
        yield connection
