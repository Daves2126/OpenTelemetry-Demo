"""Domain entities for the Payment system."""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

from .enums import PaymentStatus
from .value_objects import Amount, OrderId, PaymentId, PaymentReason


@dataclass
class Payment:
    """Payment entity representing a payment transaction."""
    
    order_id: OrderId
    amount: Amount
    status: PaymentStatus
    timestamp: datetime
    reason: Optional[PaymentReason] = None
    payment_id: Optional[PaymentId] = None
    
    def __post_init__(self):
        """Validate payment entity after initialization."""
        if not isinstance(self.order_id, OrderId):
            raise ValueError("order_id must be an OrderId instance")
        
        if not isinstance(self.amount, Amount):
            raise ValueError("amount must be an Amount instance")
        
        if not isinstance(self.status, PaymentStatus):
            raise ValueError("status must be a PaymentStatus instance")
        
        if not isinstance(self.timestamp, datetime):
            raise ValueError("timestamp must be a datetime instance")
        
        if self.reason is not None and not isinstance(self.reason, PaymentReason):
            raise ValueError("reason must be a PaymentReason instance or None")
    
    @classmethod
    def create_new(cls, order_id: OrderId, amount: Amount) -> 'Payment':
        """Factory method to create a new payment."""
        return cls(
            order_id=order_id,
            amount=amount,
            status=PaymentStatus.PENDING,
            timestamp=datetime.now(timezone.utc),
            reason=None
        )
    
    def mark_as_successful(self) -> None:
        """Mark payment as successful."""
        self.status = PaymentStatus.SUCCESSFUL
        self.reason = None
    
    def mark_as_failed(self, reason: PaymentReason) -> None:
        """Mark payment as failed with a reason."""
        self.status = PaymentStatus.ERROR
        self.reason = reason
    
    def mark_as_pending(self) -> None:
        """Mark payment as pending."""
        self.status = PaymentStatus.PENDING
        self.reason = None
    
    @property
    def is_successful(self) -> bool:
        """Check if payment is successful."""
        return self.status.is_successful
    
    @property
    def is_failed(self) -> bool:
        """Check if payment is failed."""
        return self.status.is_failed
    
    @property
    def is_pending(self) -> bool:
        """Check if payment is pending."""
        return self.status.is_pending