"""FastAPI webhook server setup."""

from fastapi import FastAPI

from .routes import alert_router


def create_webhook_app() -> FastAPI:
    """Create and configure FastAPI app for webhook endpoints.
    
    Returns:
        Configured FastAPI application instance
    """
    app = FastAPI(
        title="Slack Bot Webhook Server",
        description="Receives webhooks from external API",
        version="1.0.0"
    )
    
    # Include routers
    app.include_router(alert_router, tags=["webhooks"])
    
    return app
