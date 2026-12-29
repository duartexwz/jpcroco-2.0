"""Monta a estrutura de rotas da api"""

from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

from api.database import close_db_pool, create_db_pool
from api.routers.user_routers import UserRouter


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Da início ao pool de conexões com
    o banco de dados
    """

    app.state.pool = await create_db_pool()
    yield
    await close_db_pool(app.state.pool)


app = FastAPI(title="Jp Croco API", version="2.0.0", lifespan=lifespan)


@app.get("/health", tags=["Health"])
async def health_check():
    """
    Verifica o estado atual da api
    """
    return {"status": "ok", "version": "2.0.0"}


api_v2_router = APIRouter(prefix="/api/v2")
user_router = UserRouter()


api_v2_router.include_router(user_router.router)

app.include_router(api_v2_router)
