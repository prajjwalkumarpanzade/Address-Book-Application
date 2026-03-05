"""Application configuration settings."""

from dataclasses import dataclass


@dataclass
class Settings:
    """Application settings."""

    sqlite_db_path: str = "address_book.db"

    @property
    def database_url(self) -> str:
        """Return the SQLAlchemy database URL."""
        return f"sqlite:///./{self.sqlite_db_path}"


settings = Settings()

