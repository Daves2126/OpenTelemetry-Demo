package com.daves.products.application;

import com.daves.products.api.dto.CreateOrderRequest;
import com.daves.products.api.dto.OrderResponse;
import com.daves.products.domain.model.Order;
import com.daves.products.domain.model.OrderItem;
import com.daves.products.domain.service.OrderService;
import com.daves.products.domain.repository.ProductRepository;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

@Component
public class OrderUseCase {
    private final OrderService orderService;
    private final ProductRepository productRepository;

    public OrderUseCase(OrderService orderService, ProductRepository productRepository) {
        this.orderService = orderService;
        this.productRepository = productRepository;
    }

    public OrderResponse createOrderWithTotal(CreateOrderRequest request) {
        // Build Order and OrderItems from DTO
        Order order = new Order();
        List<OrderItem> items = request.getItems().stream()
            .map(i -> {
                OrderItem item = new OrderItem();
                item.setProductId(i.getProductId());
                item.setQuantity(i.getQuantity());
                item.setOrder(order);
                return item;
            })
            .collect(Collectors.toList());
        order.getItems().clear();
        order.getItems().addAll(items);
        Order savedOrder = orderService.createOrder(order);
        double total = savedOrder.getItems().stream()
            .mapToDouble(item -> productRepository.findById(item.getProductId())
                .map(p -> p.getPrice() * item.getQuantity())
                .orElse(0.0))
            .sum();
        return new OrderResponse(savedOrder, total);
    }

    public Optional<Order> getOrder(Long id) {
        return orderService.getOrder(id);
    }
}