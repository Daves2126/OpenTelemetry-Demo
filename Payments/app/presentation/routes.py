"""FastAPI router configuration."""

from fastapi import APIRouter, Query
from uuid import UUID

from .controllers import PaymentController
from .models import HealthResponse, PaymentRequest, PaymentResponseModel


def create_payment_router(payment_controller: PaymentController) -> APIRouter:
    """Create and configure the payment router."""
    router = APIRouter()
    
    @router.get("/", response_model=HealthResponse)
    async def health_check():
        """Health check endpoint."""
        return await payment_controller.health_check()
    
    @router.post("/pay")
    async def process_payment(
        request: PaymentRequest,
        orderId: UUID = Query(..., description="Unique order identifier")
    ):
        """Process a payment."""
        return await payment_controller.process_payment(orderId, request)
    
    @router.get("/payment/{order_id}", response_model=PaymentResponseModel)
    async def get_payment(order_id: UUID):
        """Get payment by order ID."""
        return await payment_controller.get_payment_by_order_id(order_id)
    
    return router