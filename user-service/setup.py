import setuptools

requirements = [
    "issm-api-common",
    "issm-database-common",
    "fastapi",
    "fastapi_pagination",
    "loguru",
    "redis",
    "requests",
    "injector",
    "requests",
    "deepdiff == 8.0.1",
    "asyncpg",
    "databases[postgresql]",
    "psycopg2-binary",
    "beanie",
    "motor",
]

setuptools.setup(
    name="user-service", setup_requires=["pip"], install_requires=requirements
)
