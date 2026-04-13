"""통계 라우터 — PRD 섹션 5.1 API 명세"""
from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.common import ApiErrorResponse
from app.schemas.stats import StatsSummaryApiResponse

router = APIRouter()


@router.get(
    "/summary",
    response_model=StatsSummaryApiResponse,
    summary="지출 통계 요약 조회",
    description=(
        "월별·카테고리별·일별 지출 집계를 반환합니다.\n\n"
        "- `monthly`: 최근 6개월 월별 합계\n"
        "- `by_category`: 카테고리별 금액 및 비율(%)\n"
        "- `daily`: 선택 기간 일별 지출 추이\n"
        "- `current_month_total`: 이번 달 누적 지출\n"
        "- `top_category`: 이번 달 최다 지출 카테고리"
    ),
    responses={500: {"model": ApiErrorResponse, "description": "서버 내부 오류"}},
)
def get_stats_summary(
    start_date: Optional[date] = Query(None, description="집계 시작 날짜 (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="집계 종료 날짜 (YYYY-MM-DD)"),
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 5 — 실제 집계 쿼리 구현
    return {
        "success": True,
        "data": {
            "monthly": [],
            "by_category": [],
            "daily": [],
            "current_month_total": 0.0,
            "top_category": "",
        },
        "message": "",
    }
