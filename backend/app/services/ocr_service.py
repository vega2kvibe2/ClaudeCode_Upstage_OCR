# 2주차 Day 2 구현 예정
# Upstage Vision LLM (langchain-upstage) 기반 OCR 처리
#
# 구현 인터페이스:
#   async def analyze_receipt(image_path: str) -> dict
#     - Upstage API 호출
#     - JSON 파싱 및 정규화
#     - 반환: {"date", "store_name", "items", "total", "category"}
