"""공통 API 응답 스키마 — PRD 섹션 5.2 기준"""
from pydantic import BaseModel


class ErrorDetail(BaseModel):
    code: str
    message: str


class ApiErrorResponse(BaseModel):
    """공통 오류 응답 (4xx / 5xx)"""
    success: bool = False
    error: ErrorDetail

    model_config = {
        "json_schema_extra": {
            "example": {
                "success": False,
                "error": {
                    "code": "NOT_FOUND",
                    "message": "해당 영수증을 찾을 수 없습니다.",
                },
            }
        }
    }


class ApiSuccessResponse(BaseModel):
    """data 없이 success + message만 반환하는 응답 (DELETE 등)"""
    success: bool = True
    message: str = ""
