"""Data Transfer Objects for the Payment application."""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from ..domain.enums import PaymentStatus


@dataclass(frozen=True)
class CreatePaymentRequest:
    """DTO for creating a payment request."""
    
    order_id: UUID
    total: Decimal


@dataclass(frozen=True)
class PaymentResponse:
    """DTO for payment response."""
    
    order_id: str
    status: str
    timestamp: str
    reason: Optional[str] = None
    
    @classmethod
    def from_domain(cls, payment) -> 'PaymentResponse':
        """Create PaymentResponse from domain Payment entity."""
        return cls(
            order_id=str(payment.order_id),
            status=str(payment.status),
            timestamp=payment.timestamp.isoformat(),
            reason=str(payment.reason) if payment.reason else None
        )