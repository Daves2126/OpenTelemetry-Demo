namespace Orders.Application.Dtos;

public class CreateOrderResponse
{
    public Guid OrderId { get; set; }
    public double TotalCost { get; set; }
}