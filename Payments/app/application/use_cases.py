"""Use cases for the Payment application."""

from decimal import Decimal
from typing import Optional
from uuid import UUID

from ..domain.entities import Payment
from ..domain.exceptions import InvalidPaymentDataException, PaymentProcessingException
from ..domain.interfaces import PaymentProcessor, PaymentRepository
from ..domain.value_objects import Amount, OrderId, PaymentId
from .dtos import CreatePaymentRequest, PaymentResponse


class ProcessPaymentUseCase:
    """Use case for processing payments."""
    
    def __init__(
        self,
        payment_repository: PaymentRepository,
        payment_processor: PaymentProcessor
    ):
        self._payment_repository = payment_repository
        self._payment_processor = payment_processor
    
    async def execute(self, request: CreatePaymentRequest) -> PaymentResponse:
        """Execute payment processing use case."""
        try:
            # Create domain objects from request
            order_id = OrderId(request.order_id)
            amount = Amount(request.total)
            
            # Create new payment entity
            payment = Payment.create_new(order_id, amount)
            
            # Process the payment
            processed_payment = await self._payment_processor.process(payment)
            
            # Save the payment
            payment_id = await self._payment_repository.save(processed_payment)
            processed_payment.payment_id = payment_id
            
            # Return response DTO
            return PaymentResponse.from_domain(processed_payment)
            
        except ValueError as e:
            raise InvalidPaymentDataException(f"Invalid payment data: {str(e)}") from e
        except Exception as e:
            raise PaymentProcessingException(f"Payment processing failed: {str(e)}") from e


class GetPaymentByOrderIdUseCase:
    """Use case for retrieving payment by order ID."""
    
    def __init__(self, payment_repository: PaymentRepository):
        self._payment_repository = payment_repository
    
    async def execute(self, order_id: UUID) -> Optional[PaymentResponse]:
        """Execute get payment by order ID use case."""
        try:
            domain_order_id = OrderId(order_id)
            payment = await self._payment_repository.find_by_order_id(domain_order_id)
            
            if payment is None:
                return None
            
            return PaymentResponse.from_domain(payment)
            
        except ValueError as e:
            raise InvalidPaymentDataException(f"Invalid order ID: {str(e)}") from e