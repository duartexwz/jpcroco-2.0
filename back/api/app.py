"""Monta a estrutura de rotas da api"""

from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

from api.database import close_db_pool, create_db_pool


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Da início ao pool de conexões com
    o banco de dados
    """

    await create_db_pool()
    yield
    await close_db_pool()


app = FastAPI(title="Jp Croco API", version="2.0.0", lifespan=lifespan)


api_v2_router = APIRouter(prefix="/api/v2")


@app.get("/healt", tags=["Health"])
async def health_check():
    """
    Verifica o estado atual da api
    """
    return {"status": "ok", "version": "2.0.0"}
