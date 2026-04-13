"""카테고리 스키마 — PRD 섹션 6.3 기준"""
from typing import List
from pydantic import BaseModel


class CategoryItem(BaseModel):
    code: str
    label: str

    model_config = {
        "json_schema_extra": {"example": {"code": "dining", "label": "외식"}}
    }


class CategoriesData(BaseModel):
    categories: List[CategoryItem]


class CategoriesApiResponse(BaseModel):
    """GET /api/categories 응답"""
    success: bool = True
    data: CategoriesData
    message: str = ""
