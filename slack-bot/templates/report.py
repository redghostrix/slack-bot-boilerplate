"""Block Kit templates for report messages."""

from typing import Dict, List, Any


def create_report_blocks(report_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Create Block Kit message blocks for report result.
    
    Args:
        report_data: Report data from external API containing:
            - generated_at: Timestamp of report generation
            - summary: Report summary text
            - download_url: URL for downloading the report
        
    Returns:
        List of Block Kit blocks for Slack message
    """
    return [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": "Report Generated"}
        },
        {
            "type": "section",
            "fields": [
                {
                    "type": "mrkdwn",
                    "text": f"*Generated at:*\n{report_data.get('generated_at', 'N/A')}"
                },
                {
                    "type": "mrkdwn",
                    "text": "*Status:*\nComplete"
                }
            ]
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*Summary:*\n{report_data.get('summary', 'N/A')}"
            }
        },
        {
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "Download Report"},
                    "url": report_data.get("download_url", "https://example.com/reports/mock-report.pdf"),
                    "action_id": "download_report"
                }
            ]
        }
    ]
