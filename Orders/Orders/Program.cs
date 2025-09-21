using System.Text.Json;
using Microsoft.EntityFrameworkCore;
using Orders.Application.External;
using Orders.Application.Services;
using Orders.Domain.Repositories;
using Orders.Infrastructure.Integrations.Payments;
using Orders.Infrastructure.Integrations.Products;
using Orders.Infrastructure.Repositories.EntityFramework;
using Scalar.AspNetCore;

var builder = WebApplication.CreateBuilder(args);
builder.Configuration.AddEnvironmentVariables();

// Add services to the container.
builder.Services.AddControllers();
// Learn more about configuring OpenAPI at https://aka.ms/aspnet/openapi
builder.Services.AddOpenApi();

// Register application and infrastructure services
builder.Services.AddScoped<IOrderService, OrderService>();
builder.Services.AddScoped<IOrderRepository, EfOrderRepository>();
builder.Services.AddDbContext<OrdersDbContext>(options =>
    options.UseNpgsql(builder.Configuration.GetConnectionString("OrdersDb")));
builder.Services.Configure<ProductsApiOptions>(builder.Configuration.GetSection("ProductsApi"));
builder.Services.Configure<PaymentsApiOptions>(builder.Configuration.GetSection("PaymentsApi"));

// Register named HttpClient for ProductsApi
builder.Services.AddHttpClient("ProductsApi", (sp, client) =>
{
    var options = sp.GetRequiredService<Microsoft.Extensions.Options.IOptions<ProductsApiOptions>>().Value;
    client.BaseAddress = new Uri(options.BaseUrl);
});
// Register ProductsApiClient using the named client
builder.Services.AddScoped<IProductsApiClient, ProductsApiClient>();

// Register named HttpClient for PaymentsApi
builder.Services.AddHttpClient("PaymentsApi", (sp, client) =>
{
    var options = sp.GetRequiredService<Microsoft.Extensions.Options.IOptions<PaymentsApiOptions>>().Value;
    client.BaseAddress = new Uri(options.BaseUrl);
});
// Register PaymentsApiClient using the named client
builder.Services.AddScoped<IPaymentsApiClient, PaymentsApiClient>();

var app = builder.Build();

// Ensure database exists and apply migrations at startup
using (var scope = app.Services.CreateScope())
{
    var db = scope.ServiceProvider.GetRequiredService<OrdersDbContext>();
    db.Database.Migrate();
}

// Configure the HTTP request pipeline.
app.MapOpenApi();
app.MapScalarApiReference(options =>
{
    options.Servers = [];
    options.WithTitle("Orders API")
        //.WithFavicon("/favicon.ico")
        .WithTheme(ScalarTheme.DeepSpace)
        .WithDefaultHttpClient(ScalarTarget.CSharp, ScalarClient.HttpClient)
        .WithSidebar();
});

// Global exception handler using ProblemDetails to avoid exposing sensitive data
app.UseExceptionHandler(errorApp =>
{
    errorApp.Run(async context =>
    {
        context.Response.StatusCode = 500;
        context.Response.ContentType = "application/problem+json";
        var problemDetails = new
        {
            type = "https://tools.ietf.org/html/rfc7231#section-6.6.1",
            title = "Internal Server Error",
            status = 500,
            detail = "An unexpected error occurred. Please try again later.",
            instance = context.Request.Path
        };
        var json = JsonSerializer.Serialize(problemDetails);
        await context.Response.WriteAsync(json);
    });
});

app.UseHttpsRedirection();

app.UseAuthorization();

app.MapControllers();

app.Run();