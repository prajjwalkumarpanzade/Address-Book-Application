"""FastAPI application entry point."""

import logging
from typing import Dict

from fastapi import FastAPI

from app.db import Base, engine
from app.routers.address import router as address_router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Address Book API",
        version="1.0.0",
        description="A minimal address book API using FastAPI and SQLite.",
    )

    app.include_router(address_router)

    @app.on_event("startup")
    def on_startup() -> None:
        """Initialize application resources."""
        logger.info("Creating database tables if they do not exist.")
        Base.metadata.create_all(bind=engine)

    @app.get("/health", tags=["health"])
    def health_check() -> Dict[str, str]:
        """Simple health check endpoint."""
        return {"status": "ok"}

    return app


app = create_app()

