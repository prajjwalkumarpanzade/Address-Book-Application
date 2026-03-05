"""Pydantic schemas for request and response models."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, validator


class AddressBase(BaseModel):
    """Base fields shared by address schemas."""

    label: str = Field(..., min_length=1, max_length=100)
    street: Optional[str] = Field(None, max_length=200)
    city: Optional[str] = Field(None, max_length=100)
    state: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    postal_code: Optional[str] = Field(None, max_length=20)
    latitude: float
    longitude: float

    @validator("latitude")
    def validate_latitude(cls, value: float) -> float:
        """Ensure latitude is within valid bounds."""
        if not -90 <= value <= 90:
            raise ValueError("latitude must be between -90 and 90 degrees")
        return value

    @validator("longitude")
    def validate_longitude(cls, value: float) -> float:
        """Ensure longitude is within valid bounds."""
        if not -180 <= value <= 180:
            raise ValueError("longitude must be between -180 and 180 degrees")
        return value


class AddressCreate(AddressBase):
    """Schema for creating a new address."""

    pass


class AddressUpdate(BaseModel):
    """Schema for partially updating an address."""

    label: Optional[str] = Field(None, min_length=1, max_length=100)
    street: Optional[str] = Field(None, max_length=200)
    city: Optional[str] = Field(None, max_length=100)
    state: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=100)
    postal_code: Optional[str] = Field(None, max_length=20)
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    @validator("latitude")
    def validate_latitude(cls, value: Optional[float]) -> Optional[float]:
        """Ensure latitude is within valid bounds when provided."""
        if value is not None and not -90 <= value <= 90:
            raise ValueError("latitude must be between -90 and 90 degrees")
        return value

    @validator("longitude")
    def validate_longitude(cls, value: Optional[float]) -> Optional[float]:
        """Ensure longitude is within valid bounds when provided."""
        if value is not None and not -180 <= value <= 180:
            raise ValueError("longitude must be between -180 and 180 degrees")
        return value


class AddressRead(BaseModel):
    """Schema used for returning address data to clients."""

    id: int
    label: str
    street: Optional[str]
    city: Optional[str]
    state: Optional[str]
    country: Optional[str]
    postal_code: Optional[str]
    latitude: float
    longitude: float
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic model configuration."""

        orm_mode = True

