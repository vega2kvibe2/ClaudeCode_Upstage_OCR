"""카테고리 라우터 — PRD 섹션 6.3 카테고리 초기값"""
from fastapi import APIRouter

from app.schemas.category import CategoriesApiResponse, CategoryItem

router = APIRouter()

_CATEGORIES: list[CategoryItem] = [
    CategoryItem(code="food",      label="식료품"),
    CategoryItem(code="dining",    label="외식"),
    CategoryItem(code="shopping",  label="쇼핑"),
    CategoryItem(code="transport", label="교통"),
    CategoryItem(code="medical",   label="의료/건강"),
    CategoryItem(code="culture",   label="문화/여가"),
    CategoryItem(code="education", label="교육"),
    CategoryItem(code="etc",       label="기타"),
]


@router.get(
    "",
    response_model=CategoriesApiResponse,
    summary="카테고리 목록 조회",
    description="지출 카테고리 코드와 표시명 목록을 반환합니다. (PRD 섹션 6.3 기준)",
)
def list_categories():
    return {"success": True, "data": {"categories": _CATEGORIES}, "message": ""}
