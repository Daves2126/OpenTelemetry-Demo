using Microsoft.AspNetCore.Mvc;
using Orders.Application;
using System;
using System.Threading.Tasks;

namespace Orders.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class OrdersController : ControllerBase
    {
        private readonly IOrderService _orderService;

        public OrdersController(IOrderService orderService)
        {
            _orderService = orderService;
        }

        [HttpPost]
        public async Task<IActionResult> CreateOrder([FromBody] CreateOrderRequest request)
        {
            var result = await _orderService.CreateOrderAsync(request);
            return Ok(result);
        }

        [HttpGet("{id}")]
        public async Task<IActionResult> GetOrder(string id)
        {
            if (!Guid.TryParse(id, out var guid))
                return BadRequest("Invalid order id");
            var order = await _orderService.GetOrderAsync(guid);
            if (order == null)
                return NotFound();
            return Ok(order);
        }
    }
}
