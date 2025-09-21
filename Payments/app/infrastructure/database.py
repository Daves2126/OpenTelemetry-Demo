"""Database connection and management."""

import logging
from typing import Optional

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pymongo.errors import ConnectionFailure

from .config import DatabaseConfig

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages database connections and operations."""
    
    def __init__(self, config: DatabaseConfig):
        self._config = config
        self._client: Optional[AsyncIOMotorClient] = None
        self._database: Optional[AsyncIOMotorDatabase] = None
    
    async def connect(self) -> None:
        """Establish database connection."""
        try:
            self._client = AsyncIOMotorClient(self._config.uri)
            # Test the connection
            await self._client.admin.command('ping')
            self._database = self._client[self._config.database_name]
            logger.info(f"Successfully connected to MongoDB at {self._config.host}:{self._config.port}")
        except ConnectionFailure as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error connecting to MongoDB: {e}")
            raise
    
    async def disconnect(self) -> None:
        """Close database connection."""
        if self._client is not None:
            self._client.close()
            logger.info("Disconnected from MongoDB")
    
    @property
    def database(self) -> Optional[AsyncIOMotorDatabase]:
        """Get the database instance."""
        return self._database
    
    @property
    def is_connected(self) -> bool:
        """Check if database is connected."""
        return self._database is not None