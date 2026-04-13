from fastapi import APIRouter, Depends, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date

from app.database import get_db

router = APIRouter()


@router.post("/upload")
async def upload_receipt(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 1-2 — ocr_service, receipt_service 연동 구현
    return {"success": True, "message": "업로드 API — 2주차 구현 예정"}


@router.get("")
def list_receipts(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 3 구현 예정
    return {
        "success": True,
        "data": {
            "receipts": [],
            "total": 0,
            "page": page,
            "limit": limit,
            "total_pages": 0,
        },
    }


@router.get("/{receipt_id}")
def get_receipt(receipt_id: int, db: Session = Depends(get_db)):
    # TODO: 2주차 Day 4 구현 예정
    return {"success": True, "data": {}}


@router.put("/{receipt_id}")
def update_receipt(receipt_id: int, db: Session = Depends(get_db)):
    # TODO: 2주차 Day 4 구현 예정
    return {"success": True, "message": "수정 API — 2주차 구현 예정"}


@router.delete("/{receipt_id}")
def delete_receipt(receipt_id: int, db: Session = Depends(get_db)):
    # TODO: 2주차 Day 5 구현 예정
    return {"success": True, "message": "삭제 API — 2주차 구현 예정"}
