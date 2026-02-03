from fastapi import APIRouter, Depends
from starlette import status

from app.common.responses import ApiResponse
from app.core.context import UserContext, get_context
from app.modules.interactions.crud import get_products_example

router = APIRouter()


@router.get("/", summary="Get example of products")
async def get_example(ctx: UserContext = Depends(get_context)):
    print(f"Solicitud de tipo: {ctx.type} | ID Activo: {ctx.user_id}")
    products = await get_products_example()

    return ApiResponse(
        status=status.HTTP_200_OK,
        message="Prueba exitosa.",
        data=products["data"]["content"]
    )
