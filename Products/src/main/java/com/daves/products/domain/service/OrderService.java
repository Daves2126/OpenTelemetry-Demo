package com.daves.products.domain.service;

import com.daves.products.domain.model.Order;
import java.util.Optional;

public interface OrderService {
    Order createOrder(Order order);
    Optional<Order> getOrder(Long id);
}
