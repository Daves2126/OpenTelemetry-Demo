package com.daves.products.infrastructure.repository;

import com.daves.products.domain.model.Product;
import com.daves.products.domain.repository.ProductRepository;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface JpaProductRepository extends JpaRepository<Product, Long>, ProductRepository {
}
