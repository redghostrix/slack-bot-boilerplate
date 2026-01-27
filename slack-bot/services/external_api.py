"""External API service client."""

from typing import Optional, Dict, Any

import httpx
from loguru import logger

from ..config import config
from ..utils.auth import get_auth_token


async def call_report_endpoint() -> Optional[Dict[str, Any]]:
    """Call external API to generate a report.
    
    Makes an authenticated request to the external API's report endpoint.
    
    Returns:
        Report data dictionary if successful, None on error
    """
    url = f"{config.EXTERNAL_API_URL}/api/report"
    headers = {"Authorization": f"Bearer {get_auth_token()}"}
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            logger.info(f"Calling external API: {url}")
            response = await client.post(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            logger.info("External API call successful")
            return data
    except httpx.HTTPError as e:
        logger.error(f"HTTP error calling external API: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error calling external API: {e}")
        return None
