"""Slack Bot service entry point."""

from threading import Thread

from loguru import logger
from slack_bolt.adapter.socket_mode import SocketModeHandler
import uvicorn

from .app import create_slack_app
from .config import config
from .webhook.app import create_webhook_app


def run_webhook_server() -> None:
    """Run FastAPI webhook server in a separate thread."""
    webhook_app = create_webhook_app()
    
    uvicorn.run(
        webhook_app,
        host="0.0.0.0",
        port=config.BOT_WEBHOOK_PORT,
        log_level="info"
    )


def main() -> None:
    """Main entry point - starts both FastAPI and Slack Socket Mode handlers."""
    logger.info("Starting Slack Bot service...")
    logger.info(f"Webhook server will run on port {config.BOT_WEBHOOK_PORT}")
    
    # Create Slack app
    slack_app = create_slack_app()
    logger.info("Slack app initialized")
    
    # Start FastAPI webhook server in a separate thread
    webhook_thread = Thread(target=run_webhook_server, daemon=True)
    webhook_thread.start()
    logger.info("FastAPI webhook server started")
    
    # Start Slack Socket Mode handler (blocking)
    logger.info("Starting Slack Socket Mode handler...")
    handler = SocketModeHandler(slack_app, config.SLACK_APP_TOKEN)
    handler.start()


if __name__ == "__main__":
    main()
