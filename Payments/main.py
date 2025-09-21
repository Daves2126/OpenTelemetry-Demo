"""
Payment API - Clean Architecture Implementation

This module implements a payment processing API using hexagonal architecture,
SOLID principles, and clean code practices.
"""

import logging
from contextlib import asynccontextmanager
from uuid import UUID

import uvicorn
from fastapi import FastAPI, Query

from app.container import Container
from app.infrastructure.config import Config
from app.infrastructure.logging import setup_logging
from app.presentation.models import PaymentRequest

# Global container instance
container: Container = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    global container
    
    # Startup
    config = Config.from_env()
    setup_logging(config.app.debug)
    
    logger = logging.getLogger(__name__)
    logger.info("Starting Payment API...")
    
    try:
        container = Container(config)
        await container.initialize()
        logger.info("Payment API initialized successfully")
        
        yield
        
    except Exception as e:
        logger.error(f"Failed to initialize application: {e}")
        raise
    finally:
        # Shutdown
        logger.info("Shutting down Payment API...")
        if container:
            await container.cleanup()
        logger.info("Payment API shutdown complete")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Payment API",
        description="A clean architecture implementation of a payment processing API",
        version="2.0.0",
        lifespan=lifespan
    )
    
    return app


# Create app instance
app = create_app()


# Register routes after app creation
@app.get("/")
async def root():
    """Root endpoint for basic health check."""
    return await container.payment_controller.health_check()


@app.post("/pay")
async def process_payment_endpoint(
    request: PaymentRequest,
    orderId: UUID = Query(..., description="Unique order identifier")
):
    """Process payment endpoint."""
    return await container.payment_controller.process_payment(orderId, request)


@app.get("/payment/{order_id}")
async def get_payment_endpoint(order_id: str):
    """Get payment by order ID endpoint."""
    return await container.payment_controller.get_payment_by_order_id(UUID(order_id))


if __name__ == "__main__":
    config = Config.from_env()
    uvicorn.run(
        "main:app",
        host=config.app.host,
        port=config.app.port,
        reload=config.app.debug,
        log_level="debug" if config.app.debug else "info"
    )