from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional, List


class ReceiptItemBase(BaseModel):
    item_name: str
    quantity: int = 1
    unit_price: float
    total_price: float


class ReceiptItemCreate(ReceiptItemBase):
    pass


class ReceiptItemResponse(ReceiptItemBase):
    id: int
    receipt_id: int

    model_config = {"from_attributes": True}


class ReceiptBase(BaseModel):
    store_name: str
    date: date
    total_amount: float
    category: Optional[str] = None


class ReceiptCreate(ReceiptBase):
    items: List[ReceiptItemCreate] = []
    raw_json: Optional[str] = None
    image_path: Optional[str] = None


class ReceiptUpdate(BaseModel):
    store_name: Optional[str] = None
    date: Optional[date] = None
    total_amount: Optional[float] = None
    category: Optional[str] = None
    items: Optional[List[ReceiptItemCreate]] = None


class ReceiptResponse(ReceiptBase):
    id: int
    image_path: Optional[str] = None
    created_at: Optional[datetime] = None
    items: List[ReceiptItemResponse] = []

    model_config = {"from_attributes": True}


class ReceiptListResponse(BaseModel):
    receipts: List[ReceiptResponse]
    total: int
    page: int
    limit: int
    total_pages: int


# ── API 응답 래퍼 (PRD 섹션 5.2) ─────────────────────────────────────────────

class ReceiptData(BaseModel):
    receipt: ReceiptResponse


class ReceiptApiResponse(BaseModel):
    """단건 영수증 응답 (GET /{id}, PUT /{id})"""
    success: bool = True
    data: ReceiptData
    message: str = ""


class UploadApiResponse(BaseModel):
    """POST /upload 응답 — OCR 결과 + 저장된 영수증"""
    success: bool = True
    data: ReceiptData
    message: str = ""


class ReceiptListApiResponse(BaseModel):
    """GET / 목록 응답 — 페이지네이션 포함"""
    success: bool = True
    data: ReceiptListResponse
    message: str = ""
