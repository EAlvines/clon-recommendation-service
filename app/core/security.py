import logging
import jwt
from typing import Optional
from fastapi import Cookie
from app.core.security_schemas import UserPrincipal

logger = logging.getLogger(__name__)

try:
    with open("public_key.pem", "r") as key_file:
        PUBLIC_KEY = key_file.read()
except FileNotFoundError:
    logger.error("No se encontró public_key.pem.")
    PUBLIC_KEY = ""


def get_current_user(
        access_token: Optional[str] = Cookie(default=None)
) -> Optional[UserPrincipal]:
    if not access_token:
        return None

    try:
        payload = jwt.decode(
            access_token,
            PUBLIC_KEY,
            algorithms=["RS256"],
            options={"verify_exp": True}
        )
        return UserPrincipal(
            user_id=payload.get("sub"),
            email=payload.get("email"),
            name=payload.get("name", "Usuario"),
            roles=payload.get("roles", [])
        )

    except jwt.ExpiredSignatureError:
        logger.error("Token expirado")
        return None

    except jwt.PyJWTError as e:
        logger.error(f"Error decodificando token: {e}")
        return None
