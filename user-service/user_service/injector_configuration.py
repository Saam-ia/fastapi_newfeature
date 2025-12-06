from injector import singleton, provider, inject, Module

from issm_database_common.sql_database import SQLDatabase
from issm_database_common.nosql_database.create_database import BeanieDBClient

from user_service.config.urls import urls


class InjectorConfiguration(Module):
    @singleton
    @provider
    @inject
    def provide_sql_db_client(self) -> SQLDatabase:
        return SQLDatabase(urls.postgres_database_conn_str)

    @singleton
    @provider
    @inject
    def provide_beanie_db_client(self) -> BeanieDBClient:
        """Provide BeanieDBClient instance with the MongoDB connection string and database name."""
        return BeanieDBClient(urls.mongo_database_conn_str, "user_service")
