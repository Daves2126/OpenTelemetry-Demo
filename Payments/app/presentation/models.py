"""Request and response models for the API."""

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class PaymentRequest(BaseModel):
    """Request model for creating a payment."""
    
    total: Decimal = Field(..., gt=0, description="Payment amount (must be positive)")
    
    class Config:
        json_encoders = {
            Decimal: float
        }


class PaymentResponseModel(BaseModel):
    """Response model for payment operations."""
    
    orderId: str = Field(..., description="Order identifier")
    status: str = Field(..., description="Payment status")
    timeStamp: str = Field(..., description="Payment timestamp in ISO format")
    reason: Optional[str] = Field(None, description="Reason for payment failure")


class HealthResponse(BaseModel):
    """Response model for health check."""
    
    message: str = Field(..., description="Health status message")
    status: str = Field(default="healthy", description="Service status")