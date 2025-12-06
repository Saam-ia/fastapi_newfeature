import sqlalchemy
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session

Base = declarative_base()


class SQLDatabase:
    def __init__(self, database_connection_string):
        self.engine = sqlalchemy.create_engine(
            database_connection_string, pool_size=3, max_overflow=0
        )
        Base.metadata.create_all(bind=self.engine)
        self.db = Session(bind=self.engine)
