using System.Net;
using System.Net.Http.Json;
using Orders.Application.Common;
using Orders.Application.External;

namespace Orders.Infrastructure.Integrations.Payments;

public class PaymentsApiClient(IHttpClientFactory httpClientFactory) : IPaymentsApiClient
{
    public async Task<Result<bool>> PayAsync(Guid orderId, double total)
    {
        var httpClient = httpClientFactory.CreateClient("PaymentsApi");
        var body = new { total };
        var response = await httpClient.PostAsJsonAsync($"/pay?orderId={orderId}", body);
        if (response.IsSuccessStatusCode)
            return Result<bool>.Ok(true);
        if (response.StatusCode == HttpStatusCode.BadRequest)
        {
            var error = await response.Content.ReadAsStringAsync();
            return Result<bool>.Fail(error);
        }

        return Result<bool>.Fail("Payments API error: " + response.StatusCode);
    }
}