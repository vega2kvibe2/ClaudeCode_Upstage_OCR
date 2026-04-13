from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date

from app.database import get_db

router = APIRouter()


@router.get("/summary")
def get_stats_summary(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 5 구현 예정
    return {
        "success": True,
        "data": {
            "monthly": [],
            "by_category": [],
            "daily": [],
            "current_month_total": 0,
            "top_category": "",
        },
    }
