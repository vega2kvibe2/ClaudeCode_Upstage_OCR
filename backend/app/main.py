import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import Base, engine
from app import models  # noqa: F401 — Base에 Receipt·ReceiptItem 등록 (create_all 필수)
from app.routers import receipts, stats, categories

app = FastAPI(
    title="AI 영수증 지출 관리 시스템",
    description="Upstage Vision LLM 기반 영수증 OCR 및 지출 관리 API",
    version="1.0.0",
)

# CORS: 개발은 config.py 기본값(localhost), 운영은 ALLOWED_ORIGINS 환경변수로 주입
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB 테이블 자동 생성
Base.metadata.create_all(bind=engine)

# 업로드 디렉토리 생성 및 정적 파일 서빙
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# 라우터 등록
app.include_router(receipts.router, prefix="/api/receipts", tags=["receipts"])
app.include_router(stats.router,    prefix="/api/stats",    tags=["stats"])
app.include_router(categories.router, prefix="/api/categories", tags=["categories"])


@app.get("/")
def health_check():
    return {"status": "ok", "message": "AI 영수증 지출 관리 시스템 API가 실행 중입니다."}
