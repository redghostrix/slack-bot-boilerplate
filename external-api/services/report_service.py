"""Report generation service."""

import asyncio
from datetime import datetime, timezone

from loguru import logger

from ..config import config
from ..models import ReportResponse


async def generate_report() -> ReportResponse:
    """Generate a mock report with simulated delay.
    
    Simulates report generation work with a configurable delay,
    then returns mock report data.
    
    Returns:
        ReportResponse with mock report data
    """
    logger.info("Starting report generation...")
    
    # Simulate work with configurable delay
    delay = config.REPORT_GENERATION_DELAY
    logger.info(f"Simulating report generation with {delay}s delay...")
    await asyncio.sleep(delay)
    
    # Generate mock report data
    report = ReportResponse(
        title="Monthly Analytics Report",
        summary="This is a mock report summary. Total users: 1,234. Active sessions: 567. Revenue: $89,012.",
        generated_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        download_url="https://example.com/reports/mock-report.pdf"
    )
    
    logger.info("Report generated successfully")
    return report
