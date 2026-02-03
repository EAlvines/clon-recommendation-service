import logging
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.common.responses import ErrorResponse, ValidationErrorDetail
from datetime import datetime

logger = logging.getLogger(__name__)


async def http_exception_handler(_: Request, exc: StarletteHTTPException):
    error_content = ErrorResponse(
        status=exc.status_code,
        message=str(exc.detail),
        timestamp=datetime.now(),
        errors=None
    )
    return JSONResponse(
        status_code=exc.status_code,
        content=error_content.model_dump(mode="json")
    )


async def validation_exception_handler(_: Request, exc: RequestValidationError):
    validation_errors = []

    for error in exc.errors():
        field_name = error.get("loc")[-1] if error.get("loc") else "unknown"

        validation_errors.append(ValidationErrorDetail(
            field=str(field_name),
            message=error.get("msg"),
            rejected_value=str(error.get("input"))
        ))

    error_content = ErrorResponse(
        status=status.HTTP_400_BAD_REQUEST,
        message="Validation failed. Check 'errors' field for details.",
        timestamp=datetime.now(),
        errors=validation_errors
    )

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=error_content.model_dump(mode="json")
    )


async def general_exception_handler(_: Request, exc: Exception):
    logger.error(f"Ocurrió un error: {exc}")

    error_content = ErrorResponse(
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        message="Error en el servidor. Por favor, intenta más tarde.",
        timestamp=datetime.now(),
        errors=None
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_content.model_dump(mode="json")
    )
