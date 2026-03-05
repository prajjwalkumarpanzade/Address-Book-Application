"""CRUD operations for address resources."""

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models import Address
from app.schemas import AddressCreate, AddressUpdate
from app.utils.geo import haversine_distance_km


def create_address(db: Session, address_in: AddressCreate) -> Address:
    """Create and persist a new address."""
    address = Address(**address_in.dict())
    db.add(address)
    db.commit()
    db.refresh(address)
    return address


def get_address(db: Session, address_id: int) -> Optional[Address]:
    """Return a single address by its identifier."""
    return db.query(Address).filter(Address.id == address_id).first()


def list_addresses(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> List[Address]:
    """Return a list of addresses with basic pagination."""
    return db.query(Address).offset(skip).limit(limit).all()


def update_address(
    db: Session,
    address_id: int,
    address_in: AddressUpdate,
) -> Optional[Address]:
    """Update an existing address if it exists."""
    address = get_address(db, address_id)
    if address is None:
        return None

    update_data = address_in.dict(exclude_unset=True)
    for field_name, value in update_data.items():
        setattr(address, field_name, value)

    db.add(address)
    db.commit()
    db.refresh(address)
    return address


def delete_address(db: Session, address_id: int) -> bool:
    """Delete an address by its identifier."""
    address = get_address(db, address_id)
    if address is None:
        return False

    db.delete(address)
    db.commit()
    return True


def get_addresses_within_radius(
    db: Session,
    latitude: float,
    longitude: float,
    radius_km: float,
) -> List[Address]:
    """Return addresses within a given radius of the coordinates."""
    addresses = db.query(Address).all()
    results: List[Address] = []

    for address in addresses:
        distance = haversine_distance_km(
            latitude,
            longitude,
            address.latitude,
            address.longitude,
        )
        if distance <= radius_km:
            results.append(address)

    return results

