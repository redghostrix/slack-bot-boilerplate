"""Configuration settings for Slack Bot service."""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Centralized configuration for Slack Bot service."""
    
    # Slack credentials
    SLACK_BOT_TOKEN: str = os.getenv("SLACK_BOT_TOKEN", "")
    SLACK_APP_TOKEN: str = os.getenv("SLACK_APP_TOKEN", "")
    SLACK_CHANNEL_ID: str = os.getenv("SLACK_CHANNEL_ID", "")
    
    # Security
    WEBHOOK_SECRET: str = os.getenv("WEBHOOK_SECRET", "")
    API_AUTH_TOKEN: str = os.getenv("API_AUTH_TOKEN", "placeholder-token")
    
    # Service URLs and ports
    EXTERNAL_API_URL: str = os.getenv("EXTERNAL_API_URL", "http://localhost:8000")
    BOT_WEBHOOK_PORT: int = int(os.getenv("BOT_WEBHOOK_PORT", "3000"))
    
    # Webhook verification settings
    WEBHOOK_TIMESTAMP_TOLERANCE: int = 300  # 5 minutes in seconds
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration values are present."""
        required_fields = [
            ("SLACK_BOT_TOKEN", cls.SLACK_BOT_TOKEN),
            ("SLACK_APP_TOKEN", cls.SLACK_APP_TOKEN),
            ("SLACK_CHANNEL_ID", cls.SLACK_CHANNEL_ID),
            ("WEBHOOK_SECRET", cls.WEBHOOK_SECRET),
        ]
        
        missing = [name for name, value in required_fields if not value]
        
        if missing:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing)}"
            )


# Create singleton instance
config = Config()
