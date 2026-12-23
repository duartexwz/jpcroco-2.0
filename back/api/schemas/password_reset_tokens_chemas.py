"""Schema de reset de senha com token argon2"""

from datetime import datetime

from pydantic import BaseModel


class PasswordResetTokensSchema(BaseModel):
    """Schema do json que deve ser enviado no cadastro do reset password"""

    usuario_id: int
    token_hash: str
    expires_at: datetime
    used_at: datetime
    created_at: datetime
