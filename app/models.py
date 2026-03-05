"""Database models."""

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String

from app.db import Base


class Address(Base):
    """Represent a postal address with coordinates."""

    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    label = Column(String(100), nullable=False)
    street = Column(String(200), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    country = Column(String(100), nullable=True)
    postal_code = Column(String(20), nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    created_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

