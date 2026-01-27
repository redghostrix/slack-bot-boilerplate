"""Security utilities for webhook signing."""

import hashlib
import hmac
import time

from ..config import config


def sign_webhook_payload(payload: str) -> tuple[str, str]:
    """Sign webhook payload with HMAC-SHA256.
    
    Generates a timestamp and creates an HMAC signature of the payload
    combined with the timestamp.
    
    Args:
        payload: JSON string to sign
        
    Returns:
        Tuple of (signature, timestamp) where:
            - signature: Hex-encoded HMAC-SHA256 digest
            - timestamp: Unix timestamp as string
    """
    timestamp = str(int(time.time()))
    signing_payload = f"{timestamp}.{payload}"
    
    signature = hmac.new(
        config.WEBHOOK_SECRET.encode(),
        signing_payload.encode(),
        hashlib.sha256
    ).hexdigest()
    
    return signature, timestamp
