from typing import Generic, TypeVar, Optional, List, Any
from pydantic import BaseModel, Field
from datetime import datetime

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    status: int
    message: str = ""
    data: Optional[T] = None
    timestamp: datetime = Field(default_factory=datetime.now)

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ValidationErrorDetail(BaseModel):
    field: str
    message: str
    rejected_value: Optional[Any] = None


class ErrorResponse(BaseModel):
    status: int
    message: str
    timestamp: datetime = Field(default_factory=datetime.now)
    errors: Optional[List[ValidationErrorDetail]] = None
