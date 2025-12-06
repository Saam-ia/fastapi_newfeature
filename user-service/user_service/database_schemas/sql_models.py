from sqlalchemy import Column, Integer, String

from issm_database_common.sql_database import BaseModel, add_case_listener


class Users(BaseModel):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    username = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    image = Column(String, nullable=True)


add_case_listener(Users, "name", "username", "email")
