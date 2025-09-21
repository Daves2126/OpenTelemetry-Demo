namespace Orders.Domain.Entities;

public enum OrderStatus
{
    None = 0,
    PaymentFailed = 1,
    InsufficientProducts = 2
}