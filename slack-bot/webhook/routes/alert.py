"""Alert webhook route handler."""

from fastapi import APIRouter, Request, HTTPException, Header
from loguru import logger

from ...config import config
from ...templates.alert import create_alert_blocks
from ...utils.security import verify_webhook_signature


router = APIRouter()


@router.post("/webhook/alert")
async def receive_alert(
    request: Request,
    x_signature: str = Header(..., alias="X-Signature"),
    x_timestamp: str = Header(..., alias="X-Timestamp")
) -> dict:
    """Receive alert webhooks from external API.
    
    Verifies HMAC-SHA256 signature and timestamp, then posts alert to Slack.
    
    Args:
        request: FastAPI request object
        x_signature: HMAC signature from X-Signature header
        x_timestamp: Unix timestamp from X-Timestamp header
        
    Returns:
        Success response dictionary
        
    Raises:
        HTTPException: If signature is invalid or timestamp is expired
    """
    # Read raw body
    body = await request.body()
    
    # Verify signature
    if not verify_webhook_signature(x_signature, x_timestamp, body):
        logger.warning("Invalid webhook signature or expired timestamp")
        raise HTTPException(
            status_code=401, 
            detail="Invalid signature or expired timestamp"
        )
    
    # Parse JSON
    try:
        alert_data = await request.json()
    except Exception as e:
        logger.error(f"Failed to parse webhook body: {e}")
        raise HTTPException(status_code=422, detail="Invalid JSON body")
    
    # Extract alert fields
    severity = alert_data.get("severity", "info")
    title = alert_data.get("title", "Unknown")
    description = alert_data.get("description", "No description provided")
    
    logger.info(f"Received alert: {severity} - {title}")
    
    # Create Block Kit message
    blocks = create_alert_blocks(severity, title, description)
    
    # Post to Slack channel
    try:
        # Import here to avoid circular dependency
        from ...app import get_slack_app
        slack_app = get_slack_app()
        
        slack_app.client.chat_postMessage(
            channel=config.SLACK_CHANNEL_ID,
            blocks=blocks,
            text=f"Alert: {title}"
        )
        logger.info(f"Successfully posted alert to channel {config.SLACK_CHANNEL_ID}")
    except Exception as e:
        logger.error(f"Failed to post alert to Slack: {e}")
        raise HTTPException(status_code=500, detail="Failed to post to Slack")
    
    return {"status": "success", "message": "Alert posted to Slack"}
