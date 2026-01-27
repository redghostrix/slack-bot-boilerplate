"""Handler for app mention events."""

import asyncio
from logging import Logger

from slack_bolt import Say, App
from loguru import logger

from ...services.external_api import call_report_endpoint
from ...templates.report import create_report_blocks


def handle_app_mention(event: dict, say: Say, logger: Logger) -> None:
    """Handle app mention events from Slack.
    
    Listens for 'generate report' keyword and triggers report generation.
    Unrecognized mentions are ignored.
    
    Args:
        event: Slack event payload
        say: Function to post messages to Slack
        logger: Logger instance
    """
    text = event.get("text", "").lower()
    channel = event.get("channel")
    
    logger.info(f"Received app mention in channel {channel}: {text}")
    
    # Check for "generate report" keyword
    if "generate report" in text:
        _handle_generate_report(channel, say, logger)
    else:
        # Unrecognized mention - ignore
        logger.info(f"Ignoring unrecognized mention: {text}")


def _handle_generate_report(channel: str, say: Say, logger: Logger) -> None:
    """Handle report generation request.
    
    Args:
        channel: Slack channel ID
        say: Function to post messages to Slack
        logger: Logger instance
    """
    # Post acknowledgement
    say("Generating report...", channel=channel)
    
    # Call external API asynchronously
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        report_data = loop.run_until_complete(call_report_endpoint())
    finally:
        loop.close()
    
    if report_data:
        # Post Block Kit report message
        blocks = create_report_blocks(report_data)
        
        # Need to import the app to post message
        # This will be injected via context in the actual handler
        from ...app import get_slack_app
        slack_app = get_slack_app()
        
        slack_app.client.chat_postMessage(
            channel=channel,
            blocks=blocks,
            text="Report generated successfully"
        )
        logger.info(f"Successfully posted report to channel {channel}")
    else:
        # Post error message
        say(
            "Failed to generate report. Please try again later.",
            channel=channel
        )
        logger.error(f"Failed to generate report for channel {channel}")
