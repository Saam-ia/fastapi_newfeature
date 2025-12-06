from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from injector import Injector

from user_service.injector_configuration import InjectorConfiguration
from user_service.api.users.routes import router as users_router
from issm_api_common.api.logger import logger
from issm_database_common.nosql_database.create_database import BeanieDBClient

from user_service.database_schemas.nosql_models import User


@asynccontextmanager
async def lifespan(app: FastAPI):
    injector: Injector = Injector(InjectorConfiguration())
    beanie_client = injector.get(BeanieDBClient)
    await beanie_client.init_beanie(document_models=[User])
    yield


app = FastAPI(
    title="ISSM Fastapi Template",
    description="""This is a very fancy project, with auto docs for the API and everything.""",
    root_path="/issm/user_service",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    logger.info(f"{request.method} {request.url.path} - status {response.status_code}")
    return response


app.include_router(users_router, prefix="/api/v1/users", tags=["Users"])


@app.api_route("/", methods=["GET", "HEAD"])
async def main():
    return {"Hello": "World"}
