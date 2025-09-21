"""Configuration management for the application."""

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv


@dataclass(frozen=True)
class DatabaseConfig:
    """Database configuration."""
    
    uri: str
    database_name: str
    host: str
    port: int
    username: Optional[str]
    password: Optional[str]


@dataclass(frozen=True)
class AppConfig:
    """Application configuration."""
    
    host: str
    port: int
    debug: bool


@dataclass(frozen=True)
class Config:
    """Main configuration class."""
    
    database: DatabaseConfig
    app: AppConfig
    
    @classmethod
    def from_env(cls) -> 'Config':
        """Create configuration from environment variables."""
        load_dotenv()
        
        database_config = DatabaseConfig(
            uri=os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
            database_name=os.getenv("MONGO_DATABASE", "payments_db"),
            host=os.getenv("MONGO_HOST", "localhost"),
            port=int(os.getenv("MONGO_PORT", "27017")),
            username=os.getenv("MONGO_USERNAME"),
            password=os.getenv("MONGO_PASSWORD")
        )
        
        app_config = AppConfig(
            host=os.getenv("APP_HOST", "0.0.0.0"),
            port=int(os.getenv("APP_PORT", "8000")),
            debug=os.getenv("APP_DEBUG", "false").lower() == "true"
        )
        
        return cls(database=database_config, app=app_config)