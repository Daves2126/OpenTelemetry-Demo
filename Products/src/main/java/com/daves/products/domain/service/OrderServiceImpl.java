package com.daves.products.domain.service;

import com.daves.products.api.exception.InsufficientProductQuantityException;
import com.daves.products.domain.model.Order;
import com.daves.products.domain.model.OrderItem;
import com.daves.products.domain.model.Product;
import com.daves.products.domain.repository.OrderRepository;
import com.daves.products.domain.repository.ProductRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;
import java.util.Optional;

@Service
@Transactional
public class OrderServiceImpl implements OrderService {
    private final OrderRepository orderRepository;
    private final ProductRepository productRepository;

    public OrderServiceImpl(OrderRepository orderRepository, ProductRepository productRepository) {
        this.orderRepository = orderRepository;
        this.productRepository = productRepository;
    }

    @Override
    public Order createOrder(Order order) {
        // Check product quantities
        for (OrderItem item : order.getItems()) {
            Product product = productRepository.findById(item.getProductId())
                .orElseThrow(() -> new InsufficientProductQuantityException("Product not available: " + item.getProductId()));
            if (item.getQuantity() > product.getQuantity()) {
                throw new InsufficientProductQuantityException("Not enough products to create your order for product: " + product.getName());
            }
        }
        // Deduct quantities
        for (OrderItem item : order.getItems()) {
            Product product = productRepository.findById(item.getProductId()).get();
            product.setQuantity(product.getQuantity() - item.getQuantity());
            productRepository.save(product);
        }
        // Set the order reference in each item
        for (OrderItem item : order.getItems()) {
            item.setOrder(order);
        }
        return orderRepository.save(order);
    }

    @Override
    public Optional<Order> getOrder(Long id) {
        return orderRepository.findById(id);
    }
}
