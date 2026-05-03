"""Analytics API endpoints for chart-ready local dashboard data."""

import logging

from fastapi import APIRouter

from app.services.oracle_data_service import get_oracle_data_service

router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])
logger = logging.getLogger(__name__)


@router.get("/dashboard-summary")
async def get_dashboard_summary():
    """Get complete analytics dashboard data from the local database."""
    try:
        return get_oracle_data_service().get_dashboard_summary()
    except Exception as e:
        logger.error(f"Failed to get dashboard summary: {e}", exc_info=True)
        return {
            "status": "error",
            "error": str(e),
            "message": "Failed to retrieve analytics data",
        }
