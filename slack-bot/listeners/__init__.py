"""Listener registration module."""

from slack_bolt import App

from . import events


def register_listeners(app: App) -> None:
    """Register all listeners with the Slack app.
    
    Args:
        app: Slack Bolt app instance
    """
    events.register(app)
