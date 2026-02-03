from typing import List
from uuid import UUID

from pydantic import BaseModel


class UserPrincipal(BaseModel):
    user_id: UUID
    email: str
    name: str
    roles: List[str] = []
