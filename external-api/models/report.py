"""Report data models."""

from pydantic import BaseModel


class ReportResponse(BaseModel):
    """Response model for report endpoint.
    
    Attributes:
        title: Report title
        summary: Report summary text
        generated_at: Timestamp of report generation
        download_url: URL for downloading the full report
    """
    title: str
    summary: str
    generated_at: str
    download_url: str
