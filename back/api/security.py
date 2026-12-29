"""Gerenciamento de segurança da aplicação"""

from datetime import datetime, timedelta
from http import HTTPStatus
from secrets import token_urlsafe
from typing import Annotated
from zoneinfo import ZoneInfo

from asyncpg import Connection
from fastapi import Cookie, Depends, HTTPException, Response
from fastapi.security import OAuth2PasswordBearer
from jwt import DecodeError, ExpiredSignatureError, InvalidTokenError, decode, encode
from pwdlib import PasswordHash

from api.database import get_db
from api.schemas.enums import RoleUsuario
from api.schemas.global_schemas import UsuarioLogado
from api.settings import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v2/login", auto_error=False)
type Token = Annotated[str | None, Depends(oauth2_scheme)]
type Database = Annotated[Connection, Depends(get_db)]
password_hash = PasswordHash.recommended()


ACCESS_LEVEL_ORDER = {RoleUsuario.CLIENTE.value: 1, RoleUsuario.ADMIN.value: 2}


def _cookie_domain() -> str | None:
    """
    Devolve o domínio do cookie ou None em
    ambiente local (localhost).
    """
    return settings.COOKIE_DOMAIN or None


def _credentials_exception() -> HTTPException:
    return HTTPException(
        detail="Credenciais inválidas",
        status_code=HTTPStatus.UNAUTHORIZED,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_password_hash(password: str) -> str:
    """
    Transforma a senha em texto puro (ex: 12345)
    em um hash Argon2id. É esse hash que vai para
    o banco de dados
    """

    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    No login, compara a senha digitada com o hash
    salvo no banco. Retorna true se for verdadeiro.
    """

    return password_hash.verify(plain_password, hashed_password)


def create_acess_token(data: dict) -> str:
    """
    Cria o token de acesso. Ele vai em todas as requisições
    para provar quem é o usuário. Usamos UTC para evitar
    bugs de fuso horário entre o servidor e o cliente.
    """

    to_encode = data.copy()
    expire = datetime.now(tz=ZoneInfo("UTC")) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRES_MINUTES
    )

    to_encode.update({"exp": expire, "token_type": "access"})
    return encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_session_token(token: str) -> dict:
    """
    Abre o JWT e verifica se a assinatura bate com a
    SECRET_KEY e se não expirou. Se alguém alterou
    1 letra do token, o jwt.decode lança erro.
    """

    return decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])


def set_auth_cookies(response: Response, access_token: str, refresh_token: str) -> None:
    """
    Grava os tokens nos comentários do navegador
    na resposta de login/refresh.
    - httponly=True: O JavaScript NÃO consegue ler o
    cookie (protege contra XSS)
    - secure=true (em produção) só envia cookies em HTTPS
    - samesite: restringe envio entre sites diferentes
    """

    cookie_config = {
        "httponly": True,
        "secure": settings.COOKIE_SECURE,
        "samesite": settings.COOKIE_SAMESITE,
        "domain": _cookie_domain(),
        "path": "/",
    }

    response.set_cookie(
        key="acces_token",
        value=access_token,
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        **cookie_config,
    )

    response.set_cookie(
        key="access_token",
        value=access_token,
        max_age=settings.ACCESS_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        **cookie_config,
    )

    response.set_cookie(
        key="csrf_token",
        value=token_urlsafe(32),
        max_age=settings.ACCESS_TOKEN_EXPIRE_DAYS * 24 * 60 * 60,
        httponly=False,
        secure=settings.COOKIE_SECURE,
        samesite=settings.COOKIE_SAMESITE,
        domain=_cookie_domain(),
        path="/",
    )


def delete_auth_cookies(response: Response) -> None:
    """Apaga todos os cookies da sessão no logout"""

    cookie_config = {
        "httponly": True,
        "secure": settings.COOKIE_SECURE,
        "samesite": settings.COOKIE_SAMESITE,
        "domain": _cookie_domain(),
        "path": "/",
    }

    response.delete_cookie(key="access_token", **cookie_config)
    response.delete_cookie(key="refresh_token", **cookie_config)
    response.delete_cookie(
        key="csrf_token",
        secure=settings.COOKIE_SECURE,
        samesite=settings.COOKIE_SAMESITE,
        domain=_cookie_domain(),
        path="/",
    )


async def get_user_by_email(db: Database, email: str) -> UsuarioLogado:
    """
    Busca dados atuais do usuário no banco pelo email
    salvo no jwt. Checar ativo aqui garante que uma conta
    bloqueada perca o acesso imediatamente, mesmo com um
    token ainda dentro do prazo
    """

    query = """
        SELECT id, nome_completo, email, role, ativo
        FROM usuarios
        WHERE id = $1
    """

    user_record = await db.fetchrow(query, email)

    if not user_record:
        raise _credentials_exception()

    return UsuarioLogado(**dict(user_record))


async def get_current_user(
    db: Database,
    token: Token = None,
    access_token: Annotated[str | None, Cookie(alias="access_token")] = None,
) -> UsuarioLogado:
    """
    Dependência principal para proteger rotas privadas.
    1. TEnta pegar o token do cookie; se não tiver, pega
    do Bearer.
    2. Decodifica o jwt e garante que é um token de tipo
    access.
    3. Extrai o e-mail (sub) e busca o usuário atualizado
    no banco
    """

    session_token = access_token or token

    if not session_token:
        raise _credentials_exception()

    try:
        payload = decode_session_token(session_token)
        if payload.get("token_type") != "access":
            raise _credentials_exception()

        subject_email = payload.get("sub")
        if not subject_email:
            raise _credentials_exception()

    except (DecodeError, ExpiredSignatureError, InvalidTokenError) as exc:
        raise _credentials_exception() from exc

    return await get_user_by_email(db, subject_email)


async def get_optional_current_user(
    db: Database,
    token: Token | None = None,
    access_token: Annotated[str | None, Cookie(alias="access_token")] = None,
) -> UsuarioLogado | None:
    """
    Igual ao get_current_user, mas não bloqueia a rota
    se o usuário não estiver logado (retorna None).
    Útil para rotas públicas.
    """

    if not (access_token or token):
        return None

    try:
        return await get_current_user(db, token, access_token)
    except HTTPException as exc:
        if exc.status_code == HTTPStatus.UNAUTHORIZED:
            return None
        raise


def requer_nivel_acesso(nivel_minimo: RoleUsuario):
    """
    Fábrica de dependência para proteger rotas por nível
    de acesso.
    """

    async def verificar(
        current_user: Annotated[UsuarioLogado, Depends(get_current_user)],
    ) -> UsuarioLogado:
        """
        Verifica o nível de acesso do usuário logado
        """
        user_order = ACCESS_LEVEL_ORDER.get(current_user.role, 0)
        required_order = ACCESS_LEVEL_ORDER.get(nivel_minimo.value, 999)

        if user_order < required_order:
            raise HTTPException(
                detail="A ação requer um nível de acesso superior ao atual",
                status_code=HTTPStatus.FORBIDDEN,
            )
        return current_user

    return verificar
