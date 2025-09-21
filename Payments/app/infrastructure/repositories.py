"""MongoDB repository implementation."""

import logging
from datetime import datetime, timezone
from typing import Dict, Optional

from motor.motor_asyncio import AsyncIOMotorDatabase

from ..domain.entities import Payment
from ..domain.enums import PaymentStatus
from ..domain.interfaces import PaymentRepository
from ..domain.value_objects import Amount, OrderId, PaymentId, PaymentReason

logger = logging.getLogger(__name__)


class MongoPaymentRepository(PaymentRepository):
    """MongoDB implementation of PaymentRepository."""
    
    def __init__(self, database: AsyncIOMotorDatabase):
        self._database = database
        self._collection = database.payments
    
    async def save(self, payment: Payment) -> PaymentId:
        """Save a payment to MongoDB."""
        try:
            payment_doc = self._to_document(payment)
            result = await self._collection.insert_one(payment_doc)
            logger.info(f"Saved payment with order_id: {payment.order_id}")
            return PaymentId(str(result.inserted_id))
        except Exception as e:
            logger.error(f"Error saving payment: {e}")
            raise
    
    async def find_by_id(self, payment_id: PaymentId) -> Optional[Payment]:
        """Find a payment by its ID."""
        try:
            from bson import ObjectId
            doc = await self._collection.find_one({"_id": ObjectId(payment_id)})
            if doc:
                return self._from_document(doc)
            return None
        except Exception as e:
            logger.error(f"Error finding payment by id {payment_id}: {e}")
            return None
    
    async def find_by_order_id(self, order_id: OrderId) -> Optional[Payment]:
        """Find a payment by its order ID."""
        try:
            doc = await self._collection.find_one({"orderId": str(order_id)})
            if doc:
                return self._from_document(doc)
            return None
        except Exception as e:
            logger.error(f"Error finding payment by order_id {order_id}: {e}")
            return None
    
    def _to_document(self, payment: Payment) -> Dict:
        """Convert Payment entity to MongoDB document."""
        return {
            "orderId": str(payment.order_id),
            "total": float(payment.amount),
            "status": str(payment.status),
            "timeStamp": payment.timestamp.isoformat(),
            "reason": str(payment.reason) if payment.reason else ""
        }
    
    def _from_document(self, doc: Dict) -> Payment:
        """Convert MongoDB document to Payment entity."""
        from uuid import UUID
        
        order_id = OrderId(UUID(doc["orderId"]))
        amount = Amount(doc["total"])
        status = PaymentStatus(doc["status"])
        timestamp = datetime.fromisoformat(doc["timeStamp"].replace('Z', '+00:00'))
        
        reason = None
        if doc.get("reason"):
            reason = PaymentReason(doc["reason"])
        
        payment = Payment(
            order_id=order_id,
            amount=amount,
            status=status,
            timestamp=timestamp,
            reason=reason,
            payment_id=PaymentId(str(doc["_id"]))
        )
        
        return payment