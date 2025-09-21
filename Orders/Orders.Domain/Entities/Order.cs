namespace Orders.Domain.Entities;

public class Order
{
    public Guid Id { get; set; }
    public List<OrderItem> Items { get; set; } = new();
    public double TotalCost { get; set; }
    public DateTime Created { get; set; } = DateTime.UtcNow;
    public DateTime? Updated { get; set; }
    public OrderStatus Status { get; set; } = OrderStatus.None;
}