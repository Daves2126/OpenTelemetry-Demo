# Payment API - Clean Architecture Implementation

A modern payment processing API built with **Clean Architecture**, **SOLID principles**, and **Domain-Driven Design (DDD)** patterns.

## 🏗️ Architecture Overview

This project follows **Hexagonal Architecture** (Ports & Adapters) with clear separation of concerns:

```
├── app/
│   ├── domain/           # Business logic (entities, value objects, interfaces)
│   ├── application/      # Use cases and application services
│   ├── infrastructure/   # External dependencies (database, processors)
│   └── presentation/     # API controllers and models
├── main.py              # Application entry point
└── pyproject.toml       # Dependencies and project configuration
```

## 🔧 Key Design Patterns

### 1. **Domain-Driven Design (DDD)**
- **Entities**: `Payment` - Core business objects with identity
- **Value Objects**: `OrderId`, `Amount`, `PaymentReason` - Immutable objects
- **Enums**: `PaymentStatus` - Type-safe status representation
- **Domain Interfaces**: `PaymentRepository`, `PaymentProcessor` - Contracts

### 2. **SOLID Principles**
- **S** - Single Responsibility: Each class has one reason to change
- **O** - Open/Closed: Extensible without modification
- **L** - Liskov Substitution: Implementations are interchangeable
- **I** - Interface Segregation: Focused, minimal interfaces
- **D** - Dependency Inversion: Depend on abstractions, not concretions

### 3. **Clean Architecture Layers**
- **Domain Layer**: Business rules and entities (innermost)
- **Application Layer**: Use cases and orchestration
- **Infrastructure Layer**: External concerns (database, external APIs)
- **Presentation Layer**: API controllers and serialization (outermost)

## 🚀 Features

- ✅ **Type Safety** with Pydantic and Python type hints
- ✅ **UUID Validation** for order identifiers
- ✅ **Proper HTTP Status Codes** (200, 202, 400, 500, 503)
- ✅ **Async/Await** support throughout
- ✅ **Dependency Injection** with custom container
- ✅ **Structured Logging** with configurable levels
- ✅ **MongoDB Integration** with Motor (async driver)
- ✅ **Configuration Management** via environment variables
- ✅ **Exception Handling** with custom domain exceptions
- ✅ **Application Lifecycle Management** (startup/shutdown)

## 🔄 Data Flow

1. **HTTP Request** → Presentation Layer (FastAPI controllers)
2. **Validation** → Pydantic models ensure data integrity
3. **Use Case Execution** → Application layer orchestrates business logic
4. **Domain Logic** → Entities and value objects enforce business rules
5. **Persistence** → Infrastructure layer handles data storage
6. **Response** → DTOs convert domain objects back to API responses

## 🛠️ Installation & Setup

1. **Install Dependencies**:
   ```bash
   uv sync
   ```

2. **Environment Configuration**:
   ```bash
   # .env file
   MONGO_URI="mongodb://admin:password123@localhost:27017/"
   MONGO_DATABASE="payments_db"
   MONGO_HOST="localhost"
   MONGO_PORT="27017"
   MONGO_USERNAME="admin"
   MONGO_PASSWORD="password123"
   ```

3. **Start MongoDB**:
   ```bash
   podman compose up -d
   ```

4. **Run Application**:
   ```bash
   uv run main.py
   ```

## 📡 API Endpoints

### POST `/pay`
Process a new payment:
```json
{
  "orderId": "123e4567-e89b-12d3-a456-426614174000",
  "total": 99.99
}
```

**Responses**:
- `200 OK` - Payment successful
- `202 Accepted` - Payment pending
- `400 Bad Request` - Payment failed
- `422 Unprocessable Entity` - Invalid data
- `500 Internal Server Error` - Processing error

### GET `/payment/{order_id}`
Retrieve payment by order ID:
```json
{
  "orderId": "123e4567-e89b-12d3-a456-426614174000",
  "status": "Successful",
  "timeStamp": "2025-09-20T15:30:45.123456+00:00",
  "reason": null
}
```

## 🎯 Benefits of This Architecture

1. **Maintainability**: Clear separation makes code easy to understand and modify
2. **Testability**: Each layer can be tested in isolation with mocks
3. **Flexibility**: Easy to swap implementations (e.g., different databases)
4. **Scalability**: Well-defined boundaries support team scaling
5. **Reliability**: Strong typing and validation prevent runtime errors
6. **Extensibility**: New features fit naturally into existing patterns

## 🔍 Code Quality Features

- **Type Hints**: Full type coverage for IDE support and static analysis
- **Immutable Value Objects**: Prevent accidental state mutations
- **Custom Exceptions**: Domain-specific error handling
- **Async Programming**: Non-blocking I/O operations
- **Dependency Injection**: Loose coupling between components
- **Configuration Management**: Environment-based settings
- **Structured Logging**: Consistent, searchable log output
