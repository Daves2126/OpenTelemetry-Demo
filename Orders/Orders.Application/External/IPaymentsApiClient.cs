using Orders.Application.Common;

namespace Orders.Application.External;

public interface IPaymentsApiClient
{
    Task<Result<bool>> PayAsync(Guid orderId, double total);
}