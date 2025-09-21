package com.daves.products.infrastructure.repository;

import com.daves.products.domain.model.Order;
import com.daves.products.domain.repository.OrderRepository;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface JpaOrderRepository extends JpaRepository<Order, Long>, OrderRepository {
}