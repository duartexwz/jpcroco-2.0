"""Cria o enum de status da entrega e status do
pedido com base na tabela enum do banco de dados"""

from enum import IntEnum, StrEnum


class StatusPedidoEnum(StrEnum):
    """Cria o o enum de status do pedido"""

    PENDENTE = "pendente"
    PAGO = "pago"
    PRONTO_RETIRADA = "pronto_retirada"
    ENVIADO = "enviado"
    ENTREGUE = "entregue"
    RECUSADO = "recusado"
    CANCELADO = "cancelado"


class TipoEntregaEnum(StrEnum):
    """Cria o enum de tipo de entrega do produto"""
    SUPERFRETE = "superfrete"
    MELHOR_ENVIO = "melhorenvio"
    UBER_DIRECT = "uber_direct"
    UBER = "retirad_uber"
    RETIRADA_LOCAL = "retirada_local"


class StatusPagamentoEnum(StrEnum):
    """Cria o enum de status do pagamento do cliente"""

    APPROVED = "approved"
    REJECTED = "rejected"
    IN_PROCESS = "in_process"
    PENDING = "pending"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


class TipoCupomEnum(StrEnum):
    """Cria os tipos de cupons de desconto"""

    PERCENTUAL = "percentual"
    FRETE_GRATIS = "frete_gratis"
    VALOR_FIXO = "valor_fixo"

class RoleUsuario(StrEnum):
    """Cria o tipo de role """

    ADMIN = "admin"
    CLIENTE = "cliente"

class Operador(StrEnum):
    """Cria os operadores utilizados no PostgreSql"""

    IGUAL = "="
    ILIKE = "ILIKE"
    MAIOR = ">"
    MAIOR_IGUAL = ">="
    MENOR = "<"
    MENOR_IGUAL = "<="

class NiveisAcessoEnum(StrEnum):
    """Cria os niveis acesso utilizados nos bloqueios de segurança"""

    CLIENTE = "cliente"
    ADMIN  = "admin"