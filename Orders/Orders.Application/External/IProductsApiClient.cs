using Orders.Application.Common;
using Orders.Domain.Entities;

namespace Orders.Application.External;

public interface IProductsApiClient
{
    Task<Result<(Order order, double totalCost)>> CreateOrderAsync(List<(int productId, int quantity)> items);
}