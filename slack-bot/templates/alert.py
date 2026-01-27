"""Block Kit templates for alert messages."""

from typing import Dict, List, Any


# Emoji mapping for different severity levels
SEVERITY_EMOJI = {
    "critical": ":rotating_light:",
    "warning": ":warning:",
    "info": ":information_source:"
}


def create_alert_blocks(
    severity: str, 
    title: str, 
    description: str
) -> List[Dict[str, Any]]:
    """Create Block Kit message blocks for alert.
    
    Args:
        severity: Alert severity level (critical/warning/info)
        title: Alert title
        description: Alert description text
        
    Returns:
        List of Block Kit blocks for Slack message
    """
    emoji = SEVERITY_EMOJI.get(severity.lower(), ":bell:")
    
    return [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": f"{emoji} Alert: {title}"}
        },
        {
            "type": "section",
            "fields": [
                {
                    "type": "mrkdwn",
                    "text": f"*Severity:*\n{severity.capitalize()}"
                },
                {
                    "type": "mrkdwn",
                    "text": f"*Title:*\n{title}"
                }
            ]
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*Description:*\n{description}"
            }
        }
    ]
