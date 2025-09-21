"""Payment processor implementation."""

import logging
import random

from ..domain.entities import Payment
from ..domain.enums import PaymentStatus
from ..domain.interfaces import PaymentProcessor
from ..domain.value_objects import PaymentReason

logger = logging.getLogger(__name__)


class RandomPaymentProcessor(PaymentProcessor):
    """Random payment processor for simulation purposes."""
    
    async def process(self, payment: Payment) -> Payment:
        """Process payment with random outcomes."""
        try:
            # Simulate payment processing
            status_options = [PaymentStatus.PENDING, PaymentStatus.ERROR, PaymentStatus.SUCCESSFUL]
            random_status = random.choice(status_options)
            
            if random_status == PaymentStatus.SUCCESSFUL:
                payment.mark_as_successful()
                logger.info(f"Payment for order {payment.order_id} processed successfully")
            elif random_status == PaymentStatus.ERROR:
                reason = PaymentReason("Payment failed due to a random error")
                payment.mark_as_failed(reason)
                logger.warning(f"Payment for order {payment.order_id} failed: {reason}")
            else:  # PENDING
                payment.mark_as_pending()
                logger.info(f"Payment for order {payment.order_id} is pending")
            
            return payment
            
        except Exception as e:
            logger.error(f"Error processing payment for order {payment.order_id}: {e}")
            reason = PaymentReason(f"Processing error: {str(e)}")
            payment.mark_as_failed(reason)
            return payment