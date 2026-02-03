import httpx
import logging

from app.core.discovery import get_catalog_url

logger = logging.getLogger(__name__)


async def get_products_example():
    base_url = await get_catalog_url()
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(base_url, timeout=5.0)
            response.raise_for_status()

            return response.json()

        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            logger.error(f"Error HTTP del Catalog: {e}")
            return None
        except Exception as e:
            logger.error(f"Error de conexión: {e}")
            return None
