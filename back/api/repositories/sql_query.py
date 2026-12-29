"""
Arquivo geral de queries (SqlQuer / QueryRepositorie)
e repositórios das tabelas Jp Croco
"""

from http import HTTPStatus
from typing import Any

from asyncpg import Connection
from fastapi import HTTPException

from api.schemas.enums import Operador
from api.schemas.global_schemas import PaginationModel


class SqlQuery:
    """
    Construtor de consultas SQL dinâmicas
    (padrão "builder").

    Acumula filtros (WHERE), campos de UPDATE (SET),
    ordenação (ORDER BY) e paginação e monta a query pronta com
    placeholders $1, $2 do asyngpg
    """

    # Função que instancia a classe
    def __init__(self, tabela: str, campos: list[str]):
        """Cria os parametros que serão utlizados nas querys"""

        self.tabela = tabela
        self.campos = campos

        self.condicoes: list[str] = []
        self.params: list[Any] = []
        self.sets: list[Any] = []
        self._ordenacao = ""
        self._paginacao = ""

    def _add_param(self, valor: Any) -> int:
        """Adiciona o parametro nas futuras queries"""

        self.params.append(valor)
        return len(self.params)

    def filtrar(self, campo: str, valor: Any, operador: Operador) -> "SqlQuery":
        """Adiciona uma condição ao WHERE (ignora valores nulos ou vazios)"""

        if valor is None or valor == "":
            return self

        if operador == Operador.ILIKE:
            param_valor = self._add_param(f"%{valor}%")
        else:
            param_valor = self._add_param(valor)

        self.condicoes.append(f"{campo} {operador.value} ${param_valor}")
        return self

    def definir(self, campo: str, valor: Any) -> "SqlQuery":
        """Adiciona uma atribuição "campo = $N" para UPDATE."""

        param_valor = self._add_param(valor)
        self.sets.append(f"{campo} = ${param_valor}")
        return self

    def ordenar(self, campo: str, direcao: str = "DESC") -> "SqlQuery":
        """Define a ordenação ORDER BY da consulta"""

        direcao_limpa = "ASC" if direcao.upper() == "ASC" else "DESC"
        if campo in self.campos:
            self._ordenacao = f" ORDER BY {campo} {direcao_limpa}"
        return self

    def paginacao(self, offset: int, limit: int) -> "SqlQuery":
        """Configura a paginação da consulta (OFFSET / LIMIT)"""

        offset_param = self._add_param(offset)
        limit_param = self._add_param(limit)
        self._paginacao = f" OFFSET ${offset_param} LIMIT ${limit_param}"
        return self

    def build_query(self) -> tuple[str, list[Any]]:
        """Monta a query Select final"""

        campos_str = ", ".join(self.campos)
        query = f"SELECT {campos_str} FROM {self.tabela} WHERE 1=1"

        if self.condicoes:
            query += " AND " + " AND ".join(self.condicoes)

        query += self._ordenacao + self._paginacao

        return query, self.params

    def build_update(self) -> tuple[str, list[Any]]:
        """Monta a query UPDATE final com RETURNING"""

        if not self.sets:
            raise ValueError("Nenhum campo definido para atualizar (use .definir()).")

        set_str = ", ".join(self.sets)
        query = f"UPDATE {self.tabela} SET {set_str}"

        if self.condicoes:
            query += " WHERE " + " AND ".join(self.condicoes)

        campos_str = ", ".join(self.campos)
        query += f"RETURNING {campos_str}"
        return query, self.params

    def build_insert(self, dados: dict[str, Any]) -> tuple[str, list[Any]]:
        """Monta uma query INSERT dinâmica com base nas chaves ` dados `."""

        if not dados:
            raise HTTPException(
                detail="Nenhum campo para inserir", status_code=HTTPStatus.BAD_REQUEST
            )

        colunas = []
        placeholders = []

        for campo, valor in dados.items():
            params_index = self._add_param(valor)
            colunas.append(campo)
            placeholders.append(f"${params_index}")

        campos_str = ", ".join(self.campos)
        query = f"""
            INSERT INTO {self.tabela} ({", ".join(colunas)})
            VALUES ({", ".join(placeholders)})
            RETURNING ({campos_str})
        """

        return query, self.params


class QueryRepository:
    """
    Base genérica para os repositórios de cada tabela do sistema
    JpCroco.
    """

    tabela: str
    campos: list[str]
    mapa_filtros: dict[str, Operador] = {}

    async def search(
        self,
        db: Connection,
        filtro: PaginationModel,
        order_by: str | None = None,
        order_dir: str = "DESC",
    ) -> list[dict]:
        """Lista registros aplicando filtros opcionais, ordenação e paginação"""

        builder = SqlQuery(self.tabela, self.campos)
        dados = filtro.model_dump(exclude={"offset", "limit"})

        for campo, valor in dados.items():
            operador = self.mapa_filtros.get(campo, Operador.IGUAL)
            builder.filtrar(campo, valor, operador)

        if order_by:
            builder.ordenar(order_by, order_dir)

        builder.paginacao(filtro.offset, filtro.limit)
        query, params = builder.build_query()

        resultado = await db.fetch(query, *params)
        return [dict(row) for row in resultado]

    async def buscar_por_id(self, db: Connection, id_valor: Any) -> dict | None:
        """Busca um único registro pela coluna ``id``"""

        campos_str = ", ".join(self.campos)
        query = f"SELECT {campos_str} FROM {self.tabela} WHERE id = $1"
        resultado = await db.fetchrow(query, id_valor)

        return dict(resultado) if resultado else None

    async def buscar_por_campo(
        self, db: Connection, campo: str, valor: Any
    ) -> dict | None:
        """Busca um único registro por um campo específico na tabela"""

        if campo not in self.campos:
            raise ValueError(f"Campo inválido para {self.tabela}: {campo}")

        campos_str = ", ".join(self.campos)
        query = f"SELECT {campos_str} FROM {self.tabela} WHERE {campo} = $1"
        resultado = await db.fetchrow(query, valor)

        return dict(resultado) if resultado else None

    async def buscar_por_username(self, db: Connection, username: str) -> dict | None:
        """Busca um usuário pela coluna `` email `` usado no login"""
        return await self.buscar_por_campo(db, "email", username)

    async def buscar_com_join(
        self,
        db: Connection,
        joins: list[tuple[str, str]],
        campos_select: list[str],
        filtros: dict[str, Any] | None = None,
    ) -> list[dict]:
        """Realiza uma busca com JOIN em outras tabelas"""

        joins_sql = " ".join(f"JOIN {tabela} ON {condicao}" for tabela, condicao in joins)

        campos_str = ", ".join(campos_select)
        query = f"SELECT {campos_str} FROM {self.tabela} {joins_sql}"

        params: list[Any] = []
        if filtros:
            condicoes = []
            for campo, valor in filtros.items():
                params.append(valor)
                condicoes.append(f"{campo} = ${len(params)}")
            query += " WHERE " + " AND ".join(condicoes)

        resultado = await db.fetch(query, *params)
        return [dict(row) for row in resultado]

    async def existe(
        self,
        db: Connection,
        campo: str,
        valor: Any,
        excluir_id: Any = None,
    ) -> bool:
        """Verifica a duplicidade de um campo (Opcionalmente ignorando um id)."""

        condicao = f"{campo} = $1"
        params: list[Any] = [valor]

        if excluir_id is not None:
            condicao += " AND id != $2"
            params.append(excluir_id)

        query = f"SELECT 1 FROM {self.tabela} WHERE {condicao} LIMIT 1"
        resultado = await db.fetchval(query, *params)

        return resultado is not None

    async def existe_conflito(
        self, db: Connection, filtros: dict[str, Any], excluir_id: Any = None
    ) -> bool:
        """Verifica se existe algum registro combinando todos os filtros informados."""

        if not filtros:
            raise HTTPException(
                detail="Nenhum campo informado para validar.",
                status_code=HTTPStatus.BAD_REQUEST,
            )

        condicoes: list[str] = []
        params: list[Any] = []

        for campo, valor in filtros.items():
            params.append(valor)
            condicoes.append(f"{campo}  = ${len(params)}")

        if excluir_id is not None:
            params.append(excluir_id)
            condicoes.append(f"id != ${len(params)}")

        query = f"""
            SELECT 1 FROM {self.tabela}
            WHERE {" AND ".join(condicoes)}
            LIMIT 1
        """

        resultado = await db.fetchval(query, *params)
        return resultado is not None

    async def criar(self, db: Connection, dados: dict[str, Any]) -> dict | None:
        """Insere um novo registro na
        tabela do banco de dados e retorna os campos criados."""

        builder = SqlQuery(self.tabela, self.campos)

        query, params = builder.build_insert(dados)

        resultado = await db.fetchrow(query, *params)

        return dict(resultado) if resultado else None

    async def atualizar(
        self, db: Connection, id_valor: Any, dados: dict[str, Any]
    ) -> dict | None:
        """Atualiza o valor de uma tabela de acordo com os dados inseridos."""

        if not dados:
            return None

        builder = SqlQuery(self.tabela, self.campos)
        for campo, valor in dados.items():
            builder.definir(campo, valor)
        builder.filtrar("id", id_valor, Operador.IGUAL)

        query, params = builder.build_update()
        resultado = await db.fetchrow(query, *params)
        return dict(resultado) if resultado else None

    async def deletar(self, db: Connection, id_valor: Any) -> dict | None:
        """Deleta um registro da tabela do banco de dados."""

        campos_str = ", ".join(self.campos)
        query = f"""
            DELETE FROM {self.tabela}
            WHERE id = $1
            RETURNING {campos_str}
        """

        # Faz a transação de forma segura, e caso de algum erro
        # O próprio asyncpg corrige
        async with db.transaction():
            resultado = await db.fetchrow(query, id_valor)

        return dict(resultado) if resultado else None
