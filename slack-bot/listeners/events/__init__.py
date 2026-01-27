"""Event listener registry."""

from slack_bolt import App

from .app_mention import handle_app_mention


# Matcher map for event handlers
# Add new event handlers here following the pattern: "event_name": callback_function
matcher_map = {
    "app_mention": handle_app_mention,
}


def register(app: App) -> None:
    """Register all event handlers with the Slack app.
    
    Args:
        app: Slack Bolt app instance
    """
    for event_name, callback in matcher_map.items():
        app.event(event_name)(callback)
