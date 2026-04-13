from pydantic import BaseModel
from typing import List


class MonthlyStats(BaseModel):
    month: str  # "YYYY-MM"
    total: float


class CategoryStats(BaseModel):
    category: str
    label: str
    total: float
    percentage: float


class DailyStats(BaseModel):
    date: str  # "YYYY-MM-DD"
    total: float


class StatsSummaryResponse(BaseModel):
    monthly: List[MonthlyStats]
    by_category: List[CategoryStats]
    daily: List[DailyStats]
    current_month_total: float
    top_category: str


class StatsSummaryApiResponse(BaseModel):
    """GET /api/stats/summary 응답"""
    success: bool = True
    data: StatsSummaryResponse
    message: str = ""
