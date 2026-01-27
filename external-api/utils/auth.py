"""Authentication utilities."""

from typing import Optional

from fastapi import Header, HTTPException
from loguru import logger

from ..config import config


def validate_bearer_token(authorization: Optional[str] = Header(None)) -> str:
    """Validate Bearer token from Authorization header.
    
    Placeholder implementation - compares token as raw string against env var.
    TODO: Replace with proper OAuth2 implementation.
    
    Args:
        authorization: Authorization header value (e.g., "Bearer <token>")
        
    Returns:
        The validated token string
        
    Raises:
        HTTPException: If token is missing, malformed, or invalid
    """
    if not authorization:
        logger.warning("Missing Authorization header")
        raise HTTPException(
            status_code=401, 
            detail="Missing Authorization header"
        )
    
    # Parse Bearer token
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        logger.warning(f"Invalid Authorization header format: {authorization}")
        raise HTTPException(
            status_code=401, 
            detail="Invalid Authorization header format"
        )
    
    token = parts[1]
    
    # Simple string comparison (placeholder)
    if token != config.API_AUTH_TOKEN:
        logger.warning("Invalid Bearer token")
        raise HTTPException(status_code=401, detail="Invalid token")
    
    logger.info("Bearer token validated successfully")
    return token
