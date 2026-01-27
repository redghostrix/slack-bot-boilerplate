"""Webhook dispatching service."""

import httpx
from loguru import logger

from ..config import config
from ..models import AlertRequest, AlertResponse
from ..utils.security import sign_webhook_payload


async def dispatch_alert_webhook(alert: AlertRequest) -> AlertResponse:
    """Dispatch alert to Slack Bot webhook.
    
    Signs the alert payload with HMAC-SHA256 and sends it to the
    Slack Bot's webhook endpoint.
    
    Args:
        alert: Alert data to dispatch
        
    Returns:
        AlertResponse with dispatch confirmation
        
    Raises:
        httpx.HTTPError: If webhook dispatch fails
    """
    logger.info(f"Dispatching alert webhook: {alert.severity} - {alert.title}")
    
    # Prepare webhook payload
    webhook_url = f"{config.BOT_WEBHOOK_URL}/webhook/alert"
    payload = alert.model_dump_json()
    
    # Sign payload
    signature, timestamp = sign_webhook_payload(payload)
    
    # Prepare headers
    headers = {
        "Content-Type": "application/json",
        "X-Signature": signature,
        "X-Timestamp": timestamp
    }
    
    # Send webhook
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(
            webhook_url,
            content=payload,
            headers=headers
        )
        response.raise_for_status()
    
    logger.info(f"Alert webhook sent successfully to {webhook_url}")
    
    return AlertResponse(
        status="success",
        message=f"Alert dispatched to Slack Bot webhook at {webhook_url}"
    )
