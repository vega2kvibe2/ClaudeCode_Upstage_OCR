# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## PRD 동기화 규칙
  코드나 기능을 변경할 때마다 `PRD_AI_영수증_지출관리.md`의 관련 섹션을
  변경 내용에 맞게 업데이트 합니다.

## 프로젝트 개요

AI가 영수증 이미지를 OCR로 분석하여 지출을 자동 기록·시각화하는 웹 애플리케이션.
- 백엔드: `backend/` — Python FastAPI + LangChain + Upstage Vision LLM + SQLite
- 프론트엔드: `frontend/` — React 18 + Vite + TailwindCSS + Recharts
- 기획 문서: `PRD_AI_영수증_지출관리.md` (API 명세·데이터 모델·UI 요구사항 전체 포함)
- 샘플 영수증 이미지: `images/` (OCR 테스트용)

---

## 개발 명령어

### 백엔드 (backend/)

```bash
# 가상환경 생성 및 활성화
python -m venv .venv
source .venv/Scripts/activate        # Windows
source .venv/bin/activate            # macOS/Linux

# 의존성 설치
pip install -r requirements.txt

# 개발 서버 실행 (hot reload)
uvicorn app.main:app --reload --port 8000

# API 문서 확인
# http://localhost:8000/docs  (Swagger UI)
# http://localhost:8000/redoc (ReDoc)
```

### 프론트엔드 (frontend/)

```bash
npm install
npm run dev        # 개발 서버 (http://localhost:5173)
npm run build      # 프로덕션 빌드
npm run preview    # 빌드 결과 미리보기
```

---

## 아키텍처 및 데이터 흐름

```
Browser (React)  →  FastAPI  →  Upstage Vision LLM  →  SQLite DB
                          ↑                                  ↓
                     /api/receipts/upload            /api/receipts
```

핵심 흐름: 파일 업로드 → `ocr_service.py`가 Upstage API 호출 → JSON 파싱 → `receipt_service.py`가 `receipts` + `receipt_items` 테이블에 트랜잭션으로 저장 → 프론트엔드가 결과 표시.

### 백엔드 레이어 책임 분리

| 레이어 | 위치 | 책임 |
|--------|------|------|
| routers | `app/routers/` | HTTP 수신/응답만, 비즈니스 로직 금지 |
| services | `app/services/` | 비즈니스 로직 + Upstage API 연동 |
| models | `app/models/` | SQLAlchemy ORM 테이블 정의 |
| schemas | `app/schemas/` | Pydantic 입·출력 유효성 검사 |

### API 엔드포인트 요약

| Method | URL | 설명 |
|--------|-----|------|
| POST | `/api/receipts/upload` | 파일 업로드 + OCR 분석 + DB 저장 |
| GET | `/api/receipts` | 목록 조회 (page, limit, category, start_date, end_date, keyword) |
| GET | `/api/receipts/{id}` | 상세 조회 (items 배열 포함) |
| PUT | `/api/receipts/{id}` | 수정 |
| DELETE | `/api/receipts/{id}` | DB 레코드 + 이미지 파일 동시 삭제 |
| GET | `/api/stats/summary` | 월별·카테고리별 집계 |
| GET | `/api/categories` | 카테고리 목록 |

공통 응답 형식: `{ "success": bool, "data": {}, "message": "" }` / `{ "success": false, "error": { "code": "", "message": "" } }`

### DB 스키마 핵심

- `receipts`: id, store_name, date, total_amount, category, image_path, raw_json, created_at
- `receipt_items`: id, receipt_id(FK→receipts.id ON DELETE CASCADE), item_name, quantity, unit_price, total_price
- SQLAlchemy ORM 사용 (raw SQL 금지 — SQL Injection 방지)

### 프론트엔드 구조 원칙

- `pages/`: 라우트 단위 컴포넌트, 데이터 패칭 담당
- `components/`: 순수 표현 컴포넌트, `common/` · `dashboard/` · `upload/` · `receipts/` · `charts/` 하위 분류
- `api/`: Axios 기반 API 호출 함수만 모음 (pages에서 import)

---

## 환경변수

`backend/.env` 파일에 아래 항목 필요:
```
UPSTAGE_API_KEY=your_key_here
```

`.env`는 반드시 `.gitignore`에 포함되어야 합니다. 절대 커밋하지 마세요.

---

## 브랜치 전략

```
main      ← Vercel 자동 배포 트리거
develop   ← 기능 브랜치 병합 후 통합 테스트
feature/* ← 기능 단위 개발 (예: feature/receipt-upload)
hotfix/*  ← 운영 긴급 수정
```

PR은 `feature/*` → `develop` 순으로, `main`에는 develop에서만 머지.

---

## 파일 업로드 제약

- 허용 포맷: JPG, PNG, PDF
- 최대 크기: 10MB
- 저장 위치: `backend/uploads/` 디렉토리
- MIME 타입 + 확장자 이중 검증 필수 (`file_utils.py`)

## 카테고리 코드

`food` · `dining` · `shopping` · `transport` · `medical` · `culture` · `education` · `etc`
