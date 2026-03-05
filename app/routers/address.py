"""API routes for managing addresses."""

import logging
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud
from app.db import get_db
from app.schemas import AddressCreate, AddressRead, AddressUpdate


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/addresses",
    tags=["addresses"],
)


@router.post(
    "/",
    response_model=AddressRead,
    status_code=status.HTTP_201_CREATED,
)
def create_address_endpoint(
    address_in: AddressCreate,
    db: Session = Depends(get_db),
) -> AddressRead:
    """Create a new address."""
    address = crud.create_address(db, address_in)
    logger.info("Created address with id=%s label=%s", address.id, address.label)
    return address


@router.get(
    "/within-radius",
    response_model=List[AddressRead],
)
def get_addresses_within_radius_endpoint(
    lat: float = Query(..., ge=-90, le=90, description="Latitude in degrees."),
    lon: float = Query(..., ge=-180, le=180, description="Longitude in degrees."),
    radius_km: float = Query(
        ...,
        gt=0,
        description="Radius in kilometers.",
    ),
    db: Session = Depends(get_db),
) -> List[AddressRead]:
    """Retrieve addresses within a radius of the given coordinates."""
    addresses = crud.get_addresses_within_radius(
        db=db,
        latitude=lat,
        longitude=lon,
        radius_km=radius_km,
    )
    logger.info(
        "Radius query lat=%s lon=%s radius_km=%s -> %s results",
        lat,
        lon,
        radius_km,
        len(addresses),
    )
    return addresses


@router.get(
    "/{address_id}",
    response_model=AddressRead,
)
def get_address_endpoint(
    address_id: int,
    db: Session = Depends(get_db),
) -> AddressRead:
    """Retrieve a single address by identifier."""
    address = crud.get_address(db, address_id)
    if address is None:
        logger.info("Address not found for id=%s", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found",
        )
    return address


@router.get(
    "/",
    response_model=List[AddressRead],
)
def list_addresses_endpoint(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
) -> List[AddressRead]:
    """List addresses with basic pagination."""
    addresses = crud.list_addresses(db, skip=skip, limit=limit)
    logger.info(
        "Listed %s addresses with skip=%s limit=%s",
        len(addresses),
        skip,
        limit,
    )
    return addresses


@router.patch(
    "/{address_id}",
    response_model=AddressRead,
)
def update_address_endpoint(
    address_id: int,
    address_in: AddressUpdate,
    db: Session = Depends(get_db),
) -> AddressRead:
    """Partially update an address."""
    address = crud.update_address(db, address_id, address_in)
    if address is None:
        logger.info("Address not found for update id=%s", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found",
        )
    logger.info("Updated address with id=%s", address_id)
    return address


@router.delete(
    "/{address_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_address_endpoint(
    address_id: int,
    db: Session = Depends(get_db),
) -> None:
    """Delete an address."""
    deleted = crud.delete_address(db, address_id)
    if not deleted:
        logger.info("Address not found for delete id=%s", address_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found",
        )
    logger.info("Deleted address with id=%s", address_id)
