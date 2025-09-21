"""Domain interfaces for the Payment system."""

from abc import ABC, abstractmethod
from typing import Optional

from .entities import Payment
from .value_objects import OrderId, PaymentId


class PaymentRepository(ABC):
    """Repository interface for payment persistence."""
    
    @abstractmethod
    async def save(self, payment: Payment) -> PaymentId:
        """Save a payment and return its ID."""
        pass
    
    @abstractmethod
    async def find_by_id(self, payment_id: PaymentId) -> Optional[Payment]:
        """Find a payment by its ID."""
        pass
    
    @abstractmethod
    async def find_by_order_id(self, order_id: OrderId) -> Optional[Payment]:
        """Find a payment by its order ID."""
        pass


class PaymentProcessor(ABC):
    """Interface for payment processing logic."""
    
    @abstractmethod
    async def process(self, payment: Payment) -> Payment:
        """Process a payment and return the updated payment."""
        pass