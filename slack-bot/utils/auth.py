"""Authentication utilities."""

from ..config import config


def get_auth_token() -> str:
    """Get authentication token for external API calls.
    
    Placeholder: returns a static token from config.
    TODO: Replace with OAuth flow later.
    
    Returns:
        Bearer token for API authentication
    """
    return config.API_AUTH_TOKEN
