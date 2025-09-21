"""Dependency injection container."""

import logging
from typing import Optional

from .application.use_cases import GetPaymentByOrderIdUseCase, ProcessPaymentUseCase
from .domain.interfaces import PaymentProcessor, PaymentRepository
from .infrastructure.config import Config
from .infrastructure.database import DatabaseManager
from .infrastructure.processors import RandomPaymentProcessor
from .infrastructure.repositories import MongoPaymentRepository
from .presentation.controllers import PaymentController

logger = logging.getLogger(__name__)


class Container:
    """Dependency injection container."""
    
    def __init__(self, config: Config):
        self._config = config
        self._database_manager: Optional[DatabaseManager] = None
        self._payment_repository: Optional[PaymentRepository] = None
        self._payment_processor: Optional[PaymentProcessor] = None
        self._process_payment_use_case: Optional[ProcessPaymentUseCase] = None
        self._get_payment_use_case: Optional[GetPaymentByOrderIdUseCase] = None
        self._payment_controller: Optional[PaymentController] = None
    
    async def initialize(self) -> None:
        """Initialize all dependencies."""
        await self._setup_database()
        self._setup_repositories()
        self._setup_processors()
        self._setup_use_cases()
        self._setup_controllers()
    
    async def cleanup(self) -> None:
        """Cleanup resources."""
        if self._database_manager is not None:
            await self._database_manager.disconnect()
    
    async def _setup_database(self) -> None:
        """Setup database connection."""
        self._database_manager = DatabaseManager(self._config.database)
        await self._database_manager.connect()
    
    def _setup_repositories(self) -> None:
        """Setup repositories."""
        if self._database_manager is None or self._database_manager.database is None:
            raise RuntimeError("Database not initialized")
        
        self._payment_repository = MongoPaymentRepository(self._database_manager.database)
    
    def _setup_processors(self) -> None:
        """Setup processors."""
        self._payment_processor = RandomPaymentProcessor()
    
    def _setup_use_cases(self) -> None:
        """Setup use cases."""
        if self._payment_repository is None or self._payment_processor is None:
            raise RuntimeError("Dependencies not initialized")
        
        self._process_payment_use_case = ProcessPaymentUseCase(
            self._payment_repository,
            self._payment_processor
        )
        
        self._get_payment_use_case = GetPaymentByOrderIdUseCase(
            self._payment_repository
        )
    
    def _setup_controllers(self) -> None:
        """Setup controllers."""
        if self._process_payment_use_case is None or self._get_payment_use_case is None:
            raise RuntimeError("Use cases not initialized")
        
        self._payment_controller = PaymentController(
            self._process_payment_use_case,
            self._get_payment_use_case
        )
    
    @property
    def payment_controller(self) -> PaymentController:
        """Get payment controller."""
        if self._payment_controller is None:
            raise RuntimeError("Container not initialized")
        return self._payment_controller
    
    @property
    def database_manager(self) -> DatabaseManager:
        """Get database manager."""
        if self._database_manager is None:
            raise RuntimeError("Container not initialized")
        return self._database_manager