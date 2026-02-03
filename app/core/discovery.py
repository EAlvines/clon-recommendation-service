from py_eureka_client import eureka_client
import logging

from app.core.config import settings

logger = logging.getLogger(__name__)


async def get_catalog_url():
    if not settings.ENABLE_EUREKA:
        return settings.CATALOG_SERVICE_URL
    try:
        res = await eureka_client.get_application(settings.EUREKA_SERVER, "catalog-service")
        instance = res.instances[0]
        return f"http://{instance.ipAddr}:{instance.port.port}/api/v1/products"
    except Exception as e:
        logger.error(f"Error buscando catalog-service en Eureka: {e}")
        return None
