"""Domain enums for the Payment system."""

from enum import Enum


class PaymentStatus(Enum):
    """Enumeration of possible payment statuses."""
    
    PENDING = "Pending"
    ERROR = "Error"
    SUCCESSFUL = "Successful"
    
    def __str__(self) -> str:
        return self.value
    
    @property
    def is_successful(self) -> bool:
        """Check if payment status indicates success."""
        return self == PaymentStatus.SUCCESSFUL
    
    @property
    def is_failed(self) -> bool:
        """Check if payment status indicates failure."""
        return self == PaymentStatus.ERROR
    
    @property
    def is_pending(self) -> bool:
        """Check if payment status indicates pending state."""
        return self == PaymentStatus.PENDING