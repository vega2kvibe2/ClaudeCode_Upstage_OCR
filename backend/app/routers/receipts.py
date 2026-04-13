"""영수증 라우터 — PRD 섹션 5.1 API 명세"""
from datetime import date
from typing import Optional

from fastapi import APIRouter, Body, Depends, File, Query, UploadFile
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.common import ApiErrorResponse, ApiSuccessResponse
from app.schemas.receipt import (
    ReceiptApiResponse,
    ReceiptListApiResponse,
    ReceiptUpdate,
    UploadApiResponse,
)

router = APIRouter()

_ERROR_RESPONSES = {
    400: {"model": ApiErrorResponse, "description": "잘못된 요청 (파일 형식 오류 등)"},
    404: {"model": ApiErrorResponse, "description": "영수증을 찾을 수 없음"},
    500: {"model": ApiErrorResponse, "description": "서버 내부 오류"},
}


@router.post(
    "/upload",
    response_model=UploadApiResponse,
    status_code=201,
    summary="영수증 업로드 및 OCR 분석",
    description=(
        "JPG / PNG / PDF 파일을 업로드하면 Upstage Vision LLM이 OCR 분석 후 "
        "날짜·상호명·항목·합계·카테고리를 추출하여 DB에 저장합니다.\n\n"
        "- 허용 포맷: `image/jpeg`, `image/png`, `application/pdf`\n"
        "- 최대 파일 크기: **10 MB**\n"
        "- 처리 시간: 평균 3~8초 (OCR 포함)"
    ),
    responses=_ERROR_RESPONSES,
)
async def upload_receipt(
    file: UploadFile = File(..., description="업로드할 영수증 파일 (JPG / PNG / PDF)"),
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 1-2 — file_utils.validate + ocr_service + receipt_service 연동
    return {
        "success": True,
        "data": {"receipt": {}},
        "message": "업로드 API — 2주차 구현 예정",
    }


@router.get(
    "",
    response_model=ReceiptListApiResponse,
    summary="영수증 목록 조회",
    description=(
        "저장된 영수증 목록을 최신순으로 반환합니다. "
        "카테고리·날짜 범위·키워드 필터와 페이지네이션을 지원합니다."
    ),
    responses={500: _ERROR_RESPONSES[500]},
)
def list_receipts(
    page: int = Query(1, ge=1, description="페이지 번호 (1부터 시작)"),
    limit: int = Query(20, ge=1, le=100, description="페이지당 항목 수 (최대 100)"),
    category: Optional[str] = Query(None, description="카테고리 코드 필터 (food, dining, ...)"),
    start_date: Optional[date] = Query(None, description="조회 시작 날짜 (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="조회 종료 날짜 (YYYY-MM-DD)"),
    keyword: Optional[str] = Query(None, description="상호명 키워드 검색 (부분 일치)"),
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 3 — receipt_service.get_receipts() 연동
    return {
        "success": True,
        "data": {
            "receipts": [],
            "total": 0,
            "page": page,
            "limit": limit,
            "total_pages": 0,
        },
        "message": "",
    }


@router.get(
    "/{receipt_id}",
    response_model=ReceiptApiResponse,
    summary="영수증 상세 조회",
    description="영수증 ID로 단건 조회합니다. 구매 항목(items) 배열이 포함됩니다.",
    responses=_ERROR_RESPONSES,
)
def get_receipt(
    receipt_id: int,
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 4 — receipt_service.get_receipt_by_id() 연동
    return {"success": True, "data": {"receipt": {}}, "message": ""}


@router.put(
    "/{receipt_id}",
    response_model=ReceiptApiResponse,
    summary="영수증 수정",
    description=(
        "상호명·날짜·카테고리·항목을 수정합니다. "
        "전달하지 않은 필드는 기존 값을 유지합니다 (Partial Update)."
    ),
    responses=_ERROR_RESPONSES,
)
def update_receipt(
    receipt_id: int,
    data: ReceiptUpdate = Body(...),
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 4 — receipt_service.update_receipt() 연동
    return {"success": True, "data": {"receipt": {}}, "message": ""}


@router.delete(
    "/{receipt_id}",
    response_model=ApiSuccessResponse,
    summary="영수증 삭제",
    description="영수증 레코드와 업로드된 이미지 파일을 함께 삭제합니다.",
    responses=_ERROR_RESPONSES,
)
def delete_receipt(
    receipt_id: int,
    db: Session = Depends(get_db),
):
    # TODO: 2주차 Day 5 — receipt_service.delete_receipt() + file_utils.delete_file() 연동
    return {"success": True, "message": ""}
