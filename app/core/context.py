from typing import Optional
from fastapi import Depends, Cookie
from app.core.security import get_current_user
from app.core.security_schemas import UserPrincipal


class UserContext:
    def __init__(self, principal: Optional[UserPrincipal], guest_id: Optional[str]):
        self.principal = principal
        self.guest_id = guest_id

    @property
    def is_authenticated(self) -> bool:
        return self.principal is not None

    @property
    def user_id(self) -> str:
        if self.principal:
            return str(self.principal.user_id)
        return self.guest_id or "anonymous"

    @property
    def type(self) -> str:
        return "USER" if self.principal else ("GUEST" if self.guest_id else "ANONYMOUS")


async def get_context(
        user: Optional[UserPrincipal] = Depends(get_current_user),
        guest_id: Optional[str] = Cookie(default=None, alias="guest_id")
) -> UserContext:
    return UserContext(principal=user, guest_id=guest_id)
