"""Report endpoint routes."""

from fastapi import APIRouter, Depends
from loguru import logger

from ..models import ReportResponse
from ..services import generate_report
from ..utils.auth import validate_bearer_token


router = APIRouter(prefix="/api", tags=["report"])


@router.post("/report", response_model=ReportResponse)
async def create_report(token: str = Depends(validate_bearer_token)) -> ReportResponse:
    """Generate a mock report.
    
    Simulates work with a 2-3 second delay, then returns mock report data.
    Requires Bearer token authentication.
    
    Args:
        token: Validated Bearer token (injected by dependency)
        
    Returns:
        Mock report data
    """
    logger.info("Received request to generate report")
    report = await generate_report()
    return report
