"""FastAPI controllers for the Payment API."""

import logging
from typing import Optional
from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.responses import JSONResponse

from ..application.dtos import CreatePaymentRequest
from ..application.use_cases import GetPaymentByOrderIdUseCase, ProcessPaymentUseCase
from ..domain.exceptions import InvalidPaymentDataException, PaymentProcessingException
from .models import HealthResponse, PaymentRequest, PaymentResponseModel

logger = logging.getLogger(__name__)


class PaymentController:
    """Controller for payment-related endpoints."""
    
    def __init__(
        self,
        process_payment_use_case: ProcessPaymentUseCase,
        get_payment_use_case: GetPaymentByOrderIdUseCase
    ):
        self._process_payment_use_case = process_payment_use_case
        self._get_payment_use_case = get_payment_use_case
    
    async def health_check(self) -> HealthResponse:
        """Health check endpoint."""
        return HealthResponse(message="Payments API is running")
    
    async def process_payment(self, order_id: UUID, request: PaymentRequest) -> JSONResponse:
        """Process a payment request."""
        try:
            # Convert to application DTO
            use_case_request = CreatePaymentRequest(
                order_id=order_id,
                total=request.total
            )
            
            # Execute use case
            response = await self._process_payment_use_case.execute(use_case_request)
            
            # Determine HTTP status code based on payment status
            if response.status == "Error":
                return JSONResponse(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    content={
                        "orderId": response.order_id,
                        "status": response.status,
                        "timeStamp": response.timestamp,
                        "reason": response.reason,
                    }
                )
            elif response.status == "Pending":
                return JSONResponse(
                    status_code=status.HTTP_202_ACCEPTED,
                    content={
                        "orderId": response.order_id,
                        "status": response.status,
                        "timeStamp": response.timestamp,
                        "reason": response.reason,
                    }
                )
            else:  # Successful
                return JSONResponse(
                    status_code=status.HTTP_200_OK,
                    content={
                        "orderId": response.order_id,
                        "status": response.status,
                        "timeStamp": response.timestamp,
                        "reason": response.reason,
                    }
                )
                
        except InvalidPaymentDataException as e:
            logger.warning(f"Invalid payment data: {e}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )
        except PaymentProcessingException as e:
            logger.error(f"Payment processing failed: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Payment processing failed"
            )
        except Exception as e:
            logger.error(f"Unexpected error in payment processing: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error"
            )
    
    async def get_payment_by_order_id(self, order_id: UUID) -> Optional[PaymentResponseModel]:
        """Get payment by order ID."""
        try:
            response = await self._get_payment_use_case.execute(order_id)
            
            if response is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Payment with order ID {order_id} not found"
                )
            
            return PaymentResponseModel(
                orderId=response.order_id,
                status=response.status,
                timeStamp=response.timestamp,
                reason=response.reason
            )
            
        except InvalidPaymentDataException as e:
            logger.warning(f"Invalid order ID: {e}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(e)
            )
        except Exception as e:
            logger.error(f"Unexpected error getting payment: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error"
            )