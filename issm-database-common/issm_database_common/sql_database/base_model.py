from sqlalchemy import Boolean, Column, DateTime
from sqlalchemy.sql import func

from issm_database_common.sql_database.create_database import Base


class BaseModel(Base):
    __abstract__ = True
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
    is_deleted = Column(Boolean, default=False)
