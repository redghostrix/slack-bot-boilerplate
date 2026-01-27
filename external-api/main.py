"""External API service entry point."""

from loguru import logger
import uvicorn

from .app import create_app
from .config import config


def main() -> None:
    """Main entry point - starts the FastAPI server."""
    logger.info(f"Starting External API service on port {config.EXTERNAL_API_PORT}...")
    logger.info(f"Swagger UI available at http://localhost:{config.EXTERNAL_API_PORT}/docs")
    
    # Create FastAPI app
    app = create_app()
    
    # Run server
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=config.EXTERNAL_API_PORT,
        log_level="info"
    )


if __name__ == "__main__":
    main()
