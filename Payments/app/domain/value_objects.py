"""Domain value objects for the Payment system."""

from dataclasses import dataclass
from decimal import Decimal
from typing import NewType
from uuid import UUID


@dataclass(frozen=True)
class OrderId:
    """Value object representing an order identifier."""
    
    value: UUID
    
    def __post_init__(self):
        if not isinstance(self.value, UUID):
            raise ValueError("OrderId must be a valid UUID")
    
    def __str__(self) -> str:
        return str(self.value)


@dataclass(frozen=True)
class Amount:
    """Value object representing a monetary amount."""
    
    value: Decimal
    
    def __post_init__(self):
        if not isinstance(self.value, Decimal):
            object.__setattr__(self, 'value', Decimal(str(self.value)))
        
        if self.value < 0:
            raise ValueError("Amount cannot be negative")
        
        if self.value.as_tuple().exponent < -2:
            raise ValueError("Amount cannot have more than 2 decimal places")
    
    def __str__(self) -> str:
        return str(self.value)
    
    def __float__(self) -> float:
        return float(self.value)


@dataclass(frozen=True)
class PaymentReason:
    """Value object representing a payment failure reason."""
    
    value: str
    
    def __post_init__(self):
        if not isinstance(self.value, str):
            raise ValueError("PaymentReason must be a string")
    
    def __str__(self) -> str:
        return self.value


# Type aliases for better domain expressiveness
PaymentId = NewType('PaymentId', str)