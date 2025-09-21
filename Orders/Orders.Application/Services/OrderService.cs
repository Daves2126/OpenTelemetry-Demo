using Orders.Application.Common;
using Orders.Application.Dtos;
using Orders.Application.External;
using Orders.Domain.Entities;
using Orders.Domain.Repositories;

namespace Orders.Application.Services;

public class OrderService(
    IOrderRepository orderRepository,
    IProductsApiClient productsApiClient,
    IPaymentsApiClient paymentsApiClient)
    : IOrderService
{
    public async Task<Result<CreateOrderResponse>> CreateOrderAsync(CreateOrderRequest request)
    {
        var orderId = Guid.NewGuid();
        var items = request.Items.Select(i => (i.ProductId, i.Quantity)).ToList();
        var productResult = await productsApiClient.CreateOrderAsync(items);
        if (!productResult.Success)
            return Result<CreateOrderResponse>.Fail(productResult.Error ?? "Unknown error from products API");
        var (order, totalCost) = productResult.Value;
        order.Id = orderId;
        order.TotalCost = totalCost;
        var paymentResult = await paymentsApiClient.PayAsync(orderId, totalCost);
        if (!paymentResult.Success)
            return Result<CreateOrderResponse>.Fail(paymentResult.Error ?? "Unknown error from payments API");
        await orderRepository.AddAsync(order);
        return Result<CreateOrderResponse>.Ok(new CreateOrderResponse { OrderId = orderId, TotalCost = totalCost });
    }

    public async Task<Order?> GetOrderAsync(Guid id)
    {
        return await orderRepository.GetByIdAsync(id);
    }
}