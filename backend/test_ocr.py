"""
Day 4 연동 테스트 — Upstage OCR API 동작 확인

사용법:
    python test_ocr.py                      # 기본 샘플 (01_emart.png)
    python test_ocr.py ../images/03_cu.jpg  # 특정 이미지 지정
    python test_ocr.py --all                # 전체 샘플 이미지 순차 테스트
"""
import asyncio
import io
import json
import os
import sys
from pathlib import Path

# Windows 터미널 한글/특수문자 출력 보장
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# 스크립트 위치(backend/)를 기준으로 sys.path 및 cwd 설정
BASE_DIR = Path(__file__).parent
sys.path.insert(0, str(BASE_DIR))
os.chdir(BASE_DIR)

from dotenv import load_dotenv
load_dotenv(BASE_DIR / ".env")

from app.config import settings  # noqa: E402
from app.services.ocr_service import analyze_receipt  # noqa: E402

SAMPLE_IMAGES = [
    "../images/01_emart.png",
    "../images/02_starbucks.png",
    "../images/03_cu.jpg",
    "../images/04_lotteria.png",
    "../images/07_cgv.png",
    "../images/11_taxi.png",
    "../images/GS25편의점_영수증.pdf",
]


def _print_header(image_path: str) -> None:
    print(f"\n{'='*55}")
    print(f"  이미지 : {image_path}")
    key_status = "설정됨 ✓" if settings.upstage_api_key else "미설정 ✗"
    print(f"  API Key: {key_status}")
    print("="*55)


async def run_single(image_path: str) -> bool:
    """단일 이미지 OCR 테스트. 성공 여부 반환."""
    _print_header(image_path)

    if not settings.upstage_api_key:
        print("\n[오류] UPSTAGE_API_KEY가 설정되지 않았습니다.")
        print("  1. backend/.env 파일을 열어주세요")
        print("  2. UPSTAGE_API_KEY=<실제 키> 로 수정하세요")
        print("  발급 URL: https://console.upstage.ai")
        return False

    if not Path(image_path).exists():
        print(f"\n[오류] 파일을 찾을 수 없습니다: {image_path}")
        return False

    print("\n분석 중 (Upstage API 호출)...")
    try:
        result = await analyze_receipt(image_path)

        print("\n[OCR 결과]")
        print(json.dumps(result, ensure_ascii=False, indent=2))

        # 간단한 검증
        issues = []
        if result["store_name"] == "Unknown":
            issues.append("store_name 미추출")
        if result["total"] == 0:
            issues.append("total 미추출")
        if not result["items"]:
            issues.append("items 비어있음")

        if issues:
            print(f"\n△ 주의: {', '.join(issues)}")
        else:
            print("\n✓ 테스트 성공 — 모든 필드 추출 완료")

        return True

    except Exception as exc:
        print(f"\n✗ 테스트 실패: {exc}")
        return False


async def run_all() -> None:
    """전체 샘플 이미지 순차 테스트"""
    results = []
    for img in SAMPLE_IMAGES:
        ok = await run_single(img)
        results.append((img, ok))

    print(f"\n{'='*55}")
    print("  전체 결과 요약")
    print("="*55)
    for img, ok in results:
        status = "✓" if ok else "✗"
        print(f"  {status}  {Path(img).name}")
    passed = sum(1 for _, ok in results if ok)
    print(f"\n  통과: {passed}/{len(results)}")


async def main() -> None:
    args = sys.argv[1:]

    if "--all" in args:
        await run_all()
    elif args:
        await run_single(args[0])
    else:
        await run_single(SAMPLE_IMAGES[0])


if __name__ == "__main__":
    asyncio.run(main())
