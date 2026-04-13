"""
OCR 서비스 — Upstage 2단계 파이프라인

1단계: UpstageDocumentParseLoader  → 영수증 이미지/PDF → HTML
2단계: ChatUpstage (solar-pro)      → HTML → 구조화된 JSON
"""
import asyncio
import json
import logging
import re
from datetime import datetime

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_upstage import ChatUpstage, UpstageDocumentParseLoader

from app.config import settings

logger = logging.getLogger(__name__)

VALID_CATEGORIES = {
    "food", "dining", "shopping", "transport",
    "medical", "culture", "education", "etc",
}

_SYSTEM_PROMPT = """\
영수증 HTML을 분석하여 아래 JSON만 반환하세요. 설명이나 마크다운 없이 순수 JSON만 출력하세요.

{
  "date": "YYYY-MM-DD",
  "store_name": "string",
  "items": [
    {"name": "string", "quantity": 1, "price": 0}
  ],
  "total": 0,
  "category": "food|dining|shopping|transport|medical|culture|education|etc"
}

규칙:
- date     : 영수증 날짜 (없으면 오늘 날짜, 형식: YYYY-MM-DD)
- store_name: 상호명 (없으면 "Unknown")
- items    : 구매 항목 배열 (없으면 [])
- total    : 합계금액 숫자 (없으면 items 합산)
- category : 아래 기준으로 가장 적합한 코드 1개 선택
    food      — 마트, 편의점, 식료품
    dining    — 식당, 카페, 패스트푸드
    shopping  — 의류, 전자, 백화점, 인테리어
    transport — 교통, 택시, 주유
    medical   — 병원, 약국
    culture   — 영화, 공연, 여가, 스포츠
    education — 서점, 학원
    etc       — 기타
- 모든 금액은 숫자(float)로 반환 (문자열 금지)
"""


async def analyze_receipt(image_path: str) -> dict:
    """
    영수증 이미지/PDF를 OCR 분석하여 구조화된 JSON 반환

    Args:
        image_path: 업로드된 파일 경로 (JPG / PNG / PDF)

    Returns:
        {
            "date"      : "YYYY-MM-DD",
            "store_name": "string",
            "items"     : [{"name": str, "quantity": int, "price": float}],
            "total"     : float,
            "category"  : "food|dining|shopping|transport|medical|culture|education|etc"
        }

    Raises:
        ValueError: API Key 미설정 / OCR 결과 없음 / JSON 파싱 실패
    """
    if not settings.upstage_api_key:
        raise ValueError(
            "UPSTAGE_API_KEY가 설정되지 않았습니다. backend/.env 파일을 확인하세요."
        )

    html_content = await _parse_document(image_path)
    raw_data = await _extract_json(html_content)
    return _normalize(raw_data)


# ── 내부 함수 ──────────────────────────────────────────────────────────────────

async def _parse_document(image_path: str) -> str:
    """
    UpstageDocumentParseLoader (동기 IO → 스레드 실행)
    영수증 이미지/PDF → HTML 변환
    """
    def _load() -> str:
        loader = UpstageDocumentParseLoader(
            image_path,
            api_key=settings.upstage_api_key,
            output_format="html",
            split="none",
        )
        docs = loader.load()
        return "\n".join(doc.page_content for doc in docs)

    html = await asyncio.to_thread(_load)

    if not html.strip():
        raise ValueError("OCR 결과가 비어있습니다. 이미지 품질을 확인해주세요.")

    logger.debug("Document Parse 완료 — HTML 길이: %d자", len(html))
    return html


async def _extract_json(html_content: str) -> dict:
    """
    ChatUpstage solar-pro (동기 invoke → 스레드 실행)
    HTML → 구조화된 JSON dict
    """
    def _invoke() -> str:
        llm = ChatUpstage(
            model="solar-pro",
            openai_api_key=settings.upstage_api_key,
        )
        messages = [
            SystemMessage(content=_SYSTEM_PROMPT),
            HumanMessage(content=f"영수증 HTML:\n{html_content}"),
        ]
        return llm.invoke(messages).content

    raw = await asyncio.to_thread(_invoke)
    logger.debug("ChatUpstage 응답: %s", raw[:200])
    return _parse_json(raw)


def _parse_json(text: str) -> dict:
    """마크다운 코드 블록 제거 후 JSON 파싱"""
    cleaned = re.sub(r"```(?:json)?\s*", "", text)
    cleaned = re.sub(r"```\s*$", "", cleaned, flags=re.MULTILINE).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        logger.error("JSON 파싱 실패\n원본 응답: %s", text)
        raise ValueError(f"OCR 결과 JSON 파싱 실패: {e}")


def _normalize(data: dict) -> dict:
    """타입 정규화 및 기본값 보정"""
    today = datetime.today().strftime("%Y-%m-%d")

    # 날짜 검증
    raw_date = str(data.get("date", today)).strip()
    try:
        datetime.strptime(raw_date, "%Y-%m-%d")
    except ValueError:
        raw_date = today

    # items 정규화 (name 없는 항목 제거)
    items = []
    for item in data.get("items", []):
        name = str(item.get("name", "")).strip()
        if not name:
            continue
        items.append(
            {
                "name": name,
                "quantity": max(1, int(item.get("quantity") or 1)),
                "price": float(item.get("price") or 0),
            }
        )

    # category 검증
    category = str(data.get("category", "etc")).lower().strip()
    if category not in VALID_CATEGORIES:
        category = "etc"

    # total: 명시된 값 우선, 0이면 items 합산
    total = float(data.get("total") or 0)
    if total == 0 and items:
        total = sum(i["price"] * i["quantity"] for i in items)

    return {
        "date": raw_date,
        "store_name": str(data.get("store_name", "Unknown")).strip() or "Unknown",
        "items": items,
        "total": round(total, 2),
        "category": category,
    }
