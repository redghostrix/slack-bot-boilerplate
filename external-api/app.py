"""FastAPI application initialization."""

from fastapi import FastAPI

from .config import config
from .routes import alert_router, report_router


def create_app() -> FastAPI:
    """Create and configure FastAPI application.
    
    Returns:
        Configured FastAPI application instance
    """
    # Validate configuration
    config.validate()
    
    # Initialize FastAPI app
    app = FastAPI(
        title="External API Service",
        description="External API that integrates with Slack Bot via webhooks",
        version="1.0.0"
    )
    
    # Root endpoint
    @app.get("/")
    async def root():
        """Root endpoint showing service status."""
        return {
            "service": "External API",
            "status": "running",
            "docs": "/docs"
        }
    
    # Include routers
    app.include_router(report_router)
    app.include_router(alert_router)
    
    return app
