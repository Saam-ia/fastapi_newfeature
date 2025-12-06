from fastapi import APIRouter, Depends, status

from user_service.api.users.dependencies import (
    get_user_service,
    get_beanie_user_service,
)
from user_service.api.users.schemas import UserAPI
from user_service.api.users.services import UserService, BeanieUserService

from issm_api_common.api.logger import logger

router = APIRouter()


@router.get(
    "/",
    tags=["Get all users"],
    response_model=list[UserAPI],
    status_code=status.HTTP_200_OK,
)
async def get_all_users(
    user_service: UserService = Depends(get_user_service),
) -> list[UserAPI]:
    logger.debug("Get all users endpoint hit")
    return user_service.list()  # Add await here


@router.post(
    "/",
    tags=["Create user"],
    response_model=UserAPI,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(
    user: UserAPI, user_service: UserService = Depends(get_user_service)
):
    new_user = user_service.create(user)  # Add await here
    logger.info(f"User created with id: {new_user.id}")
    return new_user


################# NO SQL DB ROUTES #################
@router.get(
    "/nosql",
    tags=["Get all nosql users"],
    response_model=list[UserAPI],
    status_code=status.HTTP_200_OK,
)
async def get_all_nosql_users(
    user_service: BeanieUserService = Depends(get_beanie_user_service),
) -> list[UserAPI]:
    logger.debug("Get all nosql users endpoint hit")
    users = await user_service.list()
    # convert objectid to string
    for user in users:
        user.id = str(user.id)
    return users


@router.post(
    "/nosql",
    tags=["Create nosql user"],
    response_model=UserAPI,
    status_code=status.HTTP_201_CREATED,
)
async def create_nosql_user(
    user: UserAPI, user_service: BeanieUserService = Depends(get_beanie_user_service)
):
    new_user = await user_service.create(user)
    logger.info(f"User created with id: {new_user.id}")
    # convert objectid to string
    new_user.id = str(new_user.id)
    return new_user