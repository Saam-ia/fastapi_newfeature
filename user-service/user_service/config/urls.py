from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_host: str = Field(..., alias="POSTGRES_DATABASE_HOST")
    database_db: str = Field(..., alias="POSTGRES_DATABASE_NAME")
    database_name: str = Field(..., alias="POSTGRES_DATABASE_USERNAME")
    database_password: str = Field(..., alias="POSTGRES_DATABASE_PASSWORD")
    database_port: int = Field(..., alias="POSTGRES_DATABASE_PORT")

    mongo_database_db: str = Field(..., alias="MONGO_DB_NAME")
    mongo_database_host: str = Field(..., alias="MONGO_DATABASE_HOST")
    mongo_database_name: str = Field("mongoadmin", alias="MONGO_INITDB_ROOT_USERNAME")
    mongo_database_password: str = Field("secret", alias="MONGO_DB_PASSWORD")
    mongo_database_port: int = Field(27017, alias="MONGO_DATABASE_PORT")

    @property
    def _database_url(self):
        return f"{self.database_host}:{self.database_port}"

    @property
    def postgres_database_conn_str(self) -> str:
        return f"postgresql+psycopg2://{self.database_name}:{self.database_password}@{self._database_url}/{self.database_db}"

    @property
    def _mongo_database_url(self):
        return f"{self.mongo_database_host}:{self.mongo_database_port}"

    @property
    def mongo_database_conn_str(self) -> str:
        return f"mongodb://{self.mongo_database_name}:{self.mongo_database_password}@{self._mongo_database_url}/{self.mongo_database_db}?authSource=admin"


urls = Settings()
