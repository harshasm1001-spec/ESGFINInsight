from datetime import datetime
from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql import func
from app.database.session import Base

class TimestampMixin:
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

class TenantMixin:
    @declared_attr
    def company_id(cls):
        from sqlalchemy import ForeignKey
        return Column(Integer, ForeignKey('companies.id', ondelete='CASCADE'), nullable=False, index=True)
