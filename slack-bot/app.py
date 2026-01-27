"""Slack application initialization."""

from slack_bolt import App

from .config import config
from .listeners import register_listeners


# Global Slack app instance
_slack_app: App = None


def create_slack_app() -> App:
    """Create and configure Slack Bolt application.
    
    Returns:
        Configured Slack App instance
    """
    global _slack_app
    
    # Validate configuration
    config.validate()
    
    # Initialize Slack app in Socket Mode
    app = App(token=config.SLACK_BOT_TOKEN)
    
    # Register all event listeners
    register_listeners(app)
    
    _slack_app = app
    return app


def get_slack_app() -> App:
    """Get the global Slack app instance.
    
    Returns:
        Slack App instance
        
    Raises:
        RuntimeError: If app has not been created yet
    """
    if _slack_app is None:
        raise RuntimeError("Slack app not initialized. Call create_slack_app() first.")
    return _slack_app
