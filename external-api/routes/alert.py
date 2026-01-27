"""Alert endpoint routes."""

import httpx
from fastapi import APIRouter, HTTPException
from loguru import logger

from ..models import AlertRequest, AlertResponse
from ..services import dispatch_alert_webhook


router = APIRouter(prefix="/api", tags=["alert"])


@router.post("/alert", response_model=AlertResponse)
async def send_alert(alert: AlertRequest) -> AlertResponse:
    """Send an alert to the Slack Bot via webhook.
    
    No authentication required on this endpoint.
    Sends a webhook POST to the Slack Bot with HMAC-SHA256 signature.
    
    Args:
        alert: Alert data (severity, title, description)
        
    Returns:
        Confirmation message
        
    Raises:
        HTTPException: If webhook dispatch fails
    """
    logger.info(f"Received alert: {alert.severity} - {alert.title}")
    
    try:
        response = await dispatch_alert_webhook(alert)
        return response
    except httpx.HTTPError as e:
        logger.error(f"Failed to send webhook: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to send webhook to Slack Bot: {str(e)}"
        )
