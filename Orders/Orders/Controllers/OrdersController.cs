using Microsoft.AspNetCore.Mvc;
using Orders.Application.Dtos;
using Orders.Application.Services;

namespace Orders.Controllers;

[ApiController]
[Route("api/[controller]")]
public class OrdersController(IOrderService orderService) : ControllerBase
{
    [HttpPost]
    public async Task<ActionResult<CreateOrderResponse>> CreateOrder([FromBody] CreateOrderRequest request)
    {
        var result = await orderService.CreateOrderAsync(request);
        if (result.Success)
            return Ok(result.Value);
        return BadRequest(new { error = result.Error });
    }

    [HttpGet("{id}")]
    public async Task<ActionResult> GetOrder(Guid id)
    {
        var order = await orderService.GetOrderAsync(id);
        if (order == null)
            return NotFound();
        return Ok(order);
    }
}