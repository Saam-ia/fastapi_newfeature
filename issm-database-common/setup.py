import setuptools

requirements = ["sqlalchemy", "pymysql", "beanie", "motor"]

setuptools.setup(
    name="issm-database-common",
    setup_requires=["pip"],
    install_requires=requirements,
)
