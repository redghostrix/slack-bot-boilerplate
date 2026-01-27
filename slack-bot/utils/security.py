"""Security utilities for webhook verification."""

import hashlib
import hmac
import time

from loguru import logger

from ..config import config


def verify_webhook_signature(
    signature: str, timestamp: str, body: bytes
) -> bool:
    """Verify HMAC-SHA256 webhook signature.
    
    Args:
        signature: The X-Signature header value
        timestamp: The X-Timestamp header value
        body: Raw request body bytes
        
    Returns:
        True if signature is valid, False otherwise
    """
    # Check timestamp is not older than 5 minutes
    try:
        request_time = int(timestamp)
        current_time = int(time.time())
        if abs(current_time - request_time) > config.WEBHOOK_TIMESTAMP_TOLERANCE:
            logger.warning(f"Timestamp too old: {timestamp}")
            return False
    except ValueError:
        logger.error(f"Invalid timestamp format: {timestamp}")
        return False
    
    # Reconstruct signing payload
    signing_payload = f"{timestamp}.{body.decode('utf-8')}"
    
    # Compute expected signature
    expected_signature = hmac.new(
        config.WEBHOOK_SECRET.encode(),
        signing_payload.encode(),
        hashlib.sha256
    ).hexdigest()
    
    # Constant-time comparison
    return hmac.compare_digest(signature, expected_signature)
