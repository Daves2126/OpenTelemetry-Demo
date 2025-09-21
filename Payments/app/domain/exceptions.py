"""Domain exceptions for the Payment system."""


class PaymentDomainException(Exception):
    """Base exception for payment domain errors."""
    pass


class InvalidPaymentDataException(PaymentDomainException):
    """Raised when payment data is invalid."""
    pass


class PaymentNotFounException(PaymentDomainException):
    """Raised when a payment is not found."""
    pass


class PaymentProcessingException(PaymentDomainException):
    """Raised when payment processing fails."""
    pass