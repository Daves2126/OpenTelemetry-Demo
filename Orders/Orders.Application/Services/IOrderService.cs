using Orders.Application.Common;
using Orders.Application.Dtos;
using Orders.Domain.Entities;

namespace Orders.Application.Services;

public interface IOrderService
{
    Task<Result<CreateOrderResponse>> CreateOrderAsync(CreateOrderRequest request);
    Task<Order?> GetOrderAsync(Guid id);
}