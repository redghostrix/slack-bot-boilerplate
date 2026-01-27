"""Configuration settings for External API service."""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Centralized configuration for External API service."""
    
    # Security
    WEBHOOK_SECRET: str = os.getenv("WEBHOOK_SECRET", "")
    API_AUTH_TOKEN: str = os.getenv("API_AUTH_TOKEN", "placeholder-token")
    
    # Service URLs and ports
    BOT_WEBHOOK_URL: str = os.getenv("BOT_WEBHOOK_URL", "http://localhost:3000")
    EXTERNAL_API_PORT: int = int(os.getenv("EXTERNAL_API_PORT", "8000"))
    
    # Report generation settings
    REPORT_GENERATION_DELAY: float = 2.5  # Seconds
    
    @classmethod
    def validate(cls) -> None:
        """Validate required configuration values are present."""
        required_fields = [
            ("WEBHOOK_SECRET", cls.WEBHOOK_SECRET),
            ("API_AUTH_TOKEN", cls.API_AUTH_TOKEN),
        ]
        
        missing = [name for name, value in required_fields if not value]
        
        if missing:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing)}"
            )


# Create singleton instance
config = Config()
