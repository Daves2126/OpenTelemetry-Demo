package com.daves.products.application;

import com.daves.products.domain.model.Product;
import com.daves.products.domain.service.ProductService;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Optional;

@Component
public class ProductUseCase {
    private final ProductService productService;

    public ProductUseCase(ProductService productService) {
        this.productService = productService;
    }

    public List<Product> getAllProducts() {
        return productService.getAllProducts();
    }

    public Optional<Product> getProduct(Long id) {
        return productService.getProduct(id);
    }

    public Product createProduct(Product product) {
        return productService.createProduct(product);
    }

    public Product updateProduct(Long id, Product product) {
        return productService.updateProduct(id, product);
    }

    public void deleteProduct(Long id) {
        productService.deleteProduct(id);
    }
}
