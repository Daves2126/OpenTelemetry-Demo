using System.Net;
using System.Net.Http;
using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.Extensions.Options;
using Orders.Application.Common;
using Orders.Application.External;
using Orders.Domain.Entities;

namespace Orders.Infrastructure.Integrations.Products;

public class ProductsApiClient(IHttpClientFactory httpClientFactory)
    : IProductsApiClient
{
    public async Task<Result<(Order order, double totalCost)>> CreateOrderAsync(
        List<(int productId, int quantity)> items)
    {
        var httpClient = httpClientFactory.CreateClient("ProductsApi");
        var body = new
        {
            items = items.Select(i => new { i.productId, i.quantity }).ToList()
        };
        var response = await httpClient.PostAsJsonAsync("/api/orders", body);
        if (response.IsSuccessStatusCode)
        {
            var result = await response.Content.ReadFromJsonAsync<ProductsOrderResponse>();
            if (result == null)
                return Result<(Order, double)>.Fail("Invalid response from products API");
            var order = new Order
            {
                Items = result.order.items.Select(i => new OrderItem
                    { Id = i.id, ProductId = i.productId, Quantity = i.quantity }).ToList()
            };
            return Result<(Order, double)>.Ok((order, result.totalCost));
        }

        if (response.StatusCode == HttpStatusCode.BadRequest)
        {
            var errorJson = await response.Content.ReadAsStringAsync();
            try
            {
                var errorObj = System.Text.Json.JsonSerializer.Deserialize<ProductsApiError>(errorJson);
                if (errorObj?.reason != null)
                    return Result<(Order, double)>.Fail(errorObj.reason);
            }
            catch
            {
                return Result<(Order, double)>.Fail(errorJson);
            }
        }

        return Result<(Order, double)>.Fail("Products API error: " + response.StatusCode);
    }

    private class ProductsOrderResponse
    {
        public ProductsOrder order { get; set; } = new();
        public double totalCost { get; set; }
    }

    private class ProductsOrder
    {
        public int id { get; set; }
        public List<ProductsOrderItem> items { get; } = new();
    }

    private class ProductsOrderItem
    {
        public int id { get; set; }
        public int productId { get; set; }
        public int quantity { get; set; }
    }

    private class ProductsApiError
    {
        public string reason { get; set; }
    }
}