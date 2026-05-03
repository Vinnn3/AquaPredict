"""
Data API endpoints.

The URL prefix is kept as /api/v1/oracle so the existing frontend keeps
working, but responses now come from the local SQLite database by default.
"""

from fastapi import APIRouter, Query
from typing import Optional
import logging

from app.services.oracle_data_service import get_oracle_data_service

router = APIRouter(prefix="/api/v1/oracle", tags=["data"])
logger = logging.getLogger(__name__)


@router.get("/precipitation/latest")
async def get_latest_precipitation(days: int = Query(7, ge=1, le=365)):
    data = get_oracle_data_service().get_latest_precipitation(days=days)
    return {"status": "success", "data": data}


@router.get("/precipitation/monthly")
async def get_monthly_precipitation(year: Optional[int] = None):
    data = get_oracle_data_service().get_monthly_summary(year=year)
    return {"status": "success", "data": data, "count": len(data)}


@router.get("/stats/predictions")
async def get_prediction_stats():
    return get_oracle_data_service().get_prediction_stats()


@router.get("/stats/weather")
async def get_weather_stats():
    return get_oracle_data_service().get_weather_stats()


@router.get("/stats/models")
async def get_model_stats():
    return get_oracle_data_service().get_model_stats()
