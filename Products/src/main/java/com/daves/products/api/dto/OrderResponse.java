package com.daves.products.api.dto;

import com.daves.products.domain.model.Order;

public class OrderResponse {
    private Order order;
    private double totalCost;

    public OrderResponse(Order order, double totalCost) {
        this.order = order;
        this.totalCost = totalCost;
    }

    public Order getOrder() {
        return order;
    }

    public void setOrder(Order order) {
        this.order = order;
    }

    public double getTotalCost() {
        return totalCost;
    }

    public void setTotalCost(double totalCost) {
        this.totalCost = totalCost;
    }
}
