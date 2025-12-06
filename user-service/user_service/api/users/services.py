from sqlalchemy import select
from typing import Optional
from injector import Injector
from issm_api_common.api.base_service import BaseService
from issm_api_common.api.base_service_beanie import BeanieBaseService
from issm_database_common.sql_database import SQLDatabase
from issm_database_common.nosql_database.create_database import BeanieDBClient

from user_service.database_schemas.sql_models import Users
from user_service.database_schemas.nosql_models import User as UserNoSQL
from user_service.injector_configuration import InjectorConfiguration


class UserService(BaseService):
    def __init__(self):
        injector: Injector = Injector(InjectorConfiguration())
        super().__init__(model=Users, db_object=injector.get(SQLDatabase))

    async def user_exists(
        self, username: Optional[str] = None, email: Optional[str] = None
    ) -> bool | ValueError:
        """Check if user exists"""
        async with self.db_object.db() as session:  # Assuming db() is an async context manager
            if username:
                stmt = select(self.model).where(self.model.username == username)
                result = await session.execute(stmt)
                user = result.scalar_one_or_none()
            elif email:
                stmt = select(self.model).where(self.model.email == email)
                result = await session.execute(stmt)
                user = result.scalar_one_or_none()
            else:
                raise ValueError("You must provide either username or email")
            return True if user else False


class BeanieUserService(BeanieBaseService):
    def __init__(self):
        super().__init__(model=UserNoSQL)
