from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
import py_eureka_client.eureka_client as eureka_client
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app.core.config import settings
from app.core.database import Base, engine
from app.api.v1.router import api_router
from app.core.exceptions import http_exception_handler, validation_exception_handler, general_exception_handler

logger = logging.getLogger(__name__)

APP_NAME = "recommendation-service"
INSTANCE_PORT = 8000

Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(_: FastAPI):
    if settings.ENABLE_EUREKA:
        await eureka_client.init_async(
            eureka_server=settings.EUREKA_SERVER,
            app_name=APP_NAME,
            instance_port=INSTANCE_PORT,
            instance_host="localhost",
            instance_ip="127.0.0.1"
        )
    else:
        logger.info("Modo Local")
    yield
    await eureka_client.stop_async()


app = FastAPI(root_path='/api', lifespan=lifespan)

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=INSTANCE_PORT)
