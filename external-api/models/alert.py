"""Alert data models."""

from enum import Enum
from pydantic import BaseModel


class Severity(str, Enum):
    """Alert severity levels."""
    critical = "critical"
    warning = "warning"
    info = "info"


class AlertRequest(BaseModel):
    """Request model for alert endpoint.
    
    Attributes:
        severity: Alert severity level (critical/warning/info)
        title: Alert title/headline
        description: Detailed alert description
    """
    severity: Severity
    title: str
    description: str


class AlertResponse(BaseModel):
    """Response model for alert endpoint.
    
    Attributes:
        status: Status of the alert dispatch
        message: Human-readable message about the dispatch
    """
    status: str
    message: str
