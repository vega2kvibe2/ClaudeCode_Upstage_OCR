# PRD: AI 영수증 지출 관리 시스템
## Product Requirements Document

| 항목 | 내용 |
|------|------|
| 문서명 | AI 영수증 지출 관리 시스템 PRD |
| 작성일 | 2026-04-12 |
| 버전 | v1.0.0 |
| 상태 | 검토 중 |
| 기반 문서 | 개요서_AI_영수증_지출관리.md v1.0.0 |

---

## 1. 제품 개요 (Product Overview)

### 1.1 제품 비전

> 영수증 한 장으로 시작하는 스마트 가계부 — 촬영만 하면 AI가 알아서 기록하고 분석한다.

### 1.2 문제 정의 (Problem Statement)

| 문제 | 현재 상황 | 영향 |
|------|-----------|------|
| 수기 가계부의 번거로움 | 매 거래마다 직접 입력 필요 | 지속성 저하, 기록 누락 |
| 기존 앱의 높은 피로감 | 항목·금액·카테고리 수동 분류 | 사용자 이탈률 증가 |
| 영수증 보관의 비효율 | 종이 영수증 분실·훼손 빈번 | 지출 내역 추적 불가 |

### 1.3 목표 사용자 (Target Users)

| 페르소나 | 특징 | 핵심 니즈 |
|----------|------|-----------|
| 직장인 A (28세) | 외식·쇼핑 지출 多, 시간 부족 | 빠른 기록, 자동화 |
| 자영업자 B (42세) | 사업 경비 영수증 관리 필요 | 카테고리 분류, 내보내기 |
| 가정주부 C (35세) | 생활비 절약 목표 | 소비 패턴 분석, 예산 관리 |

### 1.4 성공 지표 (Success Metrics)

| 지표 | 목표값 | 측정 방법 |
|------|--------|-----------|
| OCR 인식 정확도 | ≥ 90% | 샘플 영수증 100건 검증 |
| 업로드-저장 처리 시간 | ≤ 10초 | API 응답 시간 측정 |
| 사용자 만족도 | ≥ 4.0 / 5.0 | 베타 테스트 설문 |
| 월간 활성 사용자 유지율 | ≥ 60% | 4주차 재방문 비율 |

---

## 2. 범위 (Scope)

### 2.1 In-Scope (v1.0 포함)

- 영수증 이미지(JPG, PNG) 및 PDF 업로드
- Upstage Vision LLM 기반 OCR 분석 및 JSON 구조화
- SQLite DB 저장 및 CRUD
- 지출 내역 목록 조회 (필터·검색·페이지네이션)
- AI 추출 결과 수동 수정
- 월별·카테고리별·일별 통계 차트 (Recharts)
- React + FastAPI 웹 애플리케이션
- Vercel 프론트엔드 배포

### 2.2 Out-of-Scope (v1.0 제외)

- 회원가입 / 로그인 / 다중 사용자 지원
- 예산 설정 및 초과 알림
- 모바일 앱 (React Native / PWA)
- Excel / CSV / PDF 내보내기
- PostgreSQL 마이그레이션
- AI 월별 소비 리포트 자동 생성

---

## 3. 기능 요구사항 (Functional Requirements)

### FR-01. 영수증 업로드 및 OCR 분석

**우선순위:** Critical

| ID | 요구사항 | 수락 기준 |
|----|----------|-----------|
| FR-01-1 | 사용자는 JPG, PNG, PDF 파일을 업로드할 수 있어야 한다. | 3가지 포맷 모두 업로드 성공 |
| FR-01-2 | 드래그앤드롭으로 파일을 업로드할 수 있어야 한다. | 드래그앤드롭 시 파일 인식 및 미리보기 표시 |
| FR-01-3 | 업로드 후 AI 분석 진행 상태를 사용자에게 표시해야 한다. | 로딩 프로그레스바 또는 스피너 노출 |
| FR-01-4 | Upstage Vision LLM이 날짜, 상호명, 항목명, 수량, 금액, 합계를 추출해야 한다. | 6개 필드 모두 JSON으로 반환 |
| FR-01-5 | OCR 실패 시 사용자에게 오류 메시지를 표시해야 한다. | 오류 원인 포함 toast/alert 노출 |

**OCR 출력 JSON 스펙:**
```json
{
  "date": "YYYY-MM-DD",
  "store_name": "string",
  "items": [
    { "name": "string", "quantity": 1, "price": 0 }
  ],
  "total": 0,
  "category": "string"
}
```

---

### FR-02. 지출 내역 저장 및 조회

**우선순위:** Critical

| ID | 요구사항 | 수락 기준 |
|----|----------|-----------|
| FR-02-1 | OCR 결과는 자동으로 SQLite DB에 저장되어야 한다. | 업로드 완료 후 DB 레코드 생성 확인 |
| FR-02-2 | 전체 영수증 목록을 최신순으로 조회할 수 있어야 한다. | 목록 API 호출 시 created_at 내림차순 반환 |
| FR-02-3 | 날짜 범위로 영수증을 필터링할 수 있어야 한다. | 시작일~종료일 파라미터 적용 결과 검증 |
| FR-02-4 | 카테고리로 영수증을 필터링할 수 있어야 한다. | 선택 카테고리만 반환 확인 |
| FR-02-5 | 상호명 키워드로 검색할 수 있어야 한다. | 부분 일치 검색 결과 반환 |
| FR-02-6 | 목록은 페이지네이션을 지원해야 한다. | 페이지당 20건, 이전/다음 페이지 이동 가능 |

---

### FR-03. 지출 상세 조회 및 수동 수정

**우선순위:** High

| ID | 요구사항 | 수락 기준 |
|----|----------|-----------|
| FR-03-1 | 영수증 상세 페이지에서 원본 이미지를 썸네일로 볼 수 있어야 한다. | 이미지 로드 성공 확인 |
| FR-03-2 | 썸네일 클릭 시 원본 이미지를 확대 조회할 수 있어야 한다. | 모달/라이트박스로 원본 표시 |
| FR-03-3 | AI 추출 결과(상호명, 날짜, 항목, 금액)를 수동으로 수정할 수 있어야 한다. | 수정 저장 후 DB 반영 확인 |
| FR-03-4 | 항목 추가 및 삭제가 가능해야 한다. | 항목 추가/삭제 후 합계 자동 재계산 |
| FR-03-5 | 영수증 전체 삭제가 가능해야 한다. | 삭제 확인 다이얼로그 → DB 및 이미지 파일 삭제 |

---

### FR-04. 지출 통계 시각화

**우선순위:** High

| ID | 요구사항 | 수락 기준 |
|----|----------|-----------|
| FR-04-1 | 월별 지출 합계를 막대 차트(BarChart)로 표시해야 한다. | 최근 6개월 데이터 시각화 |
| FR-04-2 | 카테고리별 지출 비율을 파이 차트(PieChart)로 표시해야 한다. | 카테고리별 금액·비율(%) 표시 |
| FR-04-3 | 일별 지출 추이를 선 그래프(LineChart)로 표시해야 한다. | 선택 월의 일별 누적 지출 표시 |
| FR-04-4 | 통계 조회 기간을 사용자가 선택할 수 있어야 한다. | 기간 선택기(DateRangePicker)로 필터 적용 |
| FR-04-5 | 메인 대시보드에서 주요 통계 요약을 확인할 수 있어야 한다. | 이번 달 총 지출, 최다 지출 카테고리 표시 |

---

## 4. 비기능 요구사항 (Non-Functional Requirements)

### 4.1 성능 (Performance)

| 요구사항 | 목표 |
|----------|------|
| OCR 분석 포함 전체 처리 시간 | ≤ 10초 (네트워크 지연 제외) |
| 지출 목록 API 응답 시간 | ≤ 1초 |
| 통계 API 응답 시간 | ≤ 2초 |
| 프론트엔드 최초 로딩 시간 (FCP) | ≤ 3초 |

### 4.2 보안 (Security)

| 요구사항 | 상세 |
|----------|------|
| API Key 보호 | `UPSTAGE_API_KEY`는 서버 환경변수로만 관리, 클라이언트 노출 금지 |
| 파일 업로드 검증 | MIME 타입 및 확장자 화이트리스트 검증 (jpg, png, pdf만 허용) |
| 파일 크기 제한 | 업로드 파일 최대 10MB로 제한 |
| SQL Injection 방지 | SQLAlchemy ORM 또는 파라미터 바인딩 사용 |

### 4.3 가용성 및 배포 (Availability & Deployment)

| 요구사항 | 상세 |
|----------|------|
| 프론트엔드 가용성 | Vercel CDN 기반 99.9% SLA |
| 환경변수 관리 | Vercel Dashboard에서 `UPSTAGE_API_KEY` 등 관리 |
| CI/CD | `main` 브랜치 push → Vercel 자동 빌드·배포 |
| PR Preview | Pull Request 생성 시 Preview URL 자동 생성 |

### 4.4 유지보수성 (Maintainability)

| 요구사항 | 상세 |
|----------|------|
| 브랜치 전략 | main / develop / feature/* / hotfix/* 4단계 전략 준수 |
| 백엔드 구조 | FastAPI 라우터 모듈화 (receipts, stats, categories) |
| 프론트엔드 구조 | React 컴포넌트 단위 분리, 페이지별 디렉토리 구성 |

---

## 5. API 명세 (API Specification)

### 5.1 엔드포인트 목록

| Method | URL | 설명 | 요청 Body | 응답 |
|--------|-----|------|-----------|------|
| `POST` | `/api/receipts/upload` | 영수증 업로드 및 OCR 분석 | `multipart/form-data` (file) | OCR JSON + receipt_id |
| `GET` | `/api/receipts` | 목록 조회 | Query: page, limit, category, start_date, end_date, keyword | receipts 배열 + pagination |
| `GET` | `/api/receipts/{id}` | 상세 조회 | - | receipt + items 배열 |
| `PUT` | `/api/receipts/{id}` | 영수증 수정 | JSON (store_name, date, category, items) | 수정된 receipt |
| `DELETE` | `/api/receipts/{id}` | 영수증 삭제 | - | `{ "success": true }` |
| `GET` | `/api/stats/summary` | 통계 데이터 | Query: start_date, end_date | 월별/카테고리별 집계 |
| `GET` | `/api/categories` | 카테고리 목록 | - | categories 배열 |

### 5.2 공통 응답 형식

**성공:**
```json
{
  "success": true,
  "data": { },
  "message": "string"
}
```

**실패:**
```json
{
  "success": false,
  "error": {
    "code": "UPLOAD_FAILED",
    "message": "파일 처리 중 오류가 발생했습니다."
  }
}
```

---

## 6. 데이터 모델 (Data Model)

### 6.1 receipts 테이블

| 컬럼명 | 타입 | 제약조건 | 설명 |
|--------|------|----------|------|
| id | INTEGER | PK, AUTOINCREMENT | 영수증 고유 ID |
| store_name | TEXT | NOT NULL | 상호명 |
| date | DATE | NOT NULL | 구매 날짜 |
| total_amount | REAL | NOT NULL | 합계 금액 |
| category | TEXT | | 지출 카테고리 |
| image_path | TEXT | | 원본 이미지 저장 경로 |
| raw_json | TEXT | | LLM 출력 원본 JSON |
| created_at | DATETIME | DEFAULT CURRENT_TIMESTAMP | 레코드 생성 시각 |

### 6.2 receipt_items 테이블

| 컬럼명 | 타입 | 제약조건 | 설명 |
|--------|------|----------|------|
| id | INTEGER | PK, AUTOINCREMENT | 항목 고유 ID |
| receipt_id | INTEGER | FK → receipts.id ON DELETE CASCADE | 영수증 참조 ID |
| item_name | TEXT | NOT NULL | 상품명 |
| quantity | INTEGER | DEFAULT 1 | 수량 |
| unit_price | REAL | NOT NULL | 단가 |
| total_price | REAL | NOT NULL | 소계 (수량 × 단가) |

### 6.3 카테고리 정의 (초기값)

| 코드 | 표시명 |
|------|--------|
| food | 식료품 |
| dining | 외식 |
| shopping | 쇼핑 |
| transport | 교통 |
| medical | 의료/건강 |
| culture | 문화/여가 |
| education | 교육 |
| etc | 기타 |

---

## 7. UI/UX 요구사항 (UI/UX Requirements)

### 7.1 화면 목록 및 주요 컴포넌트

| No. | 화면명 | Route | 주요 컴포넌트 |
|:---:|--------|-------|--------------|
| 1 | 메인 대시보드 | `/` | `SummaryCard`, `MonthlyBarChart`, `CategoryPieChart`, `RecentReceiptList` |
| 2 | 영수증 업로드 | `/upload` | `FileDropzone`, `UploadPreview`, `ProgressBar`, `AnalysisResult` |
| 3 | 지출 내역 목록 | `/receipts` | `FilterBar`, `ReceiptTable`, `Pagination` |
| 4 | 지출 상세/수정 | `/receipts/:id` | `ImageViewer`, `ReceiptForm`, `ItemEditor` |
| 5 | 통계 분석 | `/stats` | `DateRangePicker`, `MonthlyBarChart`, `CategoryPieChart`, `DailyLineChart` |

### 7.2 UX 원칙

- **즉각적 피드백**: 업로드, 저장, 삭제 모든 액션에 로딩 상태 표시
- **오류 가이드**: 실패 시 원인과 해결 방법을 함께 안내
- **반응형 레이아웃**: TailwindCSS 기반 모바일~데스크탑 대응
- **수정 용이성**: AI 추출 오류를 즉시 인라인 편집으로 수정 가능

### 7.3 파일 업로드 UX 흐름

```
파일 선택 or 드래그앤드롭
        ↓
미리보기 표시 + [분석 시작] 버튼
        ↓
AI 분석 중... (프로그레스바)
        ↓
분석 결과 화면 (추출 데이터 표시)
        ↓
[수정] or [저장] 선택
        ↓
저장 완료 → 지출 내역 목록으로 이동
```

---

### 7.4 디자인 시스템 (Design System)

#### 7.4.1 컬러 팔레트 (Color Palette)

| 구분 | 토큰명 | Hex | 용도 |
|------|--------|-----|------|
| **Primary** | `primary-500` | `#6366F1` | 주요 버튼, 활성 링크, 강조 요소 |
| **Primary Dark** | `primary-700` | `#4338CA` | 버튼 hover 상태 |
| **Primary Light** | `primary-100` | `#E0E7FF` | 배지, 선택된 필터 배경 |
| **Success** | `green-500` | `#22C55E` | 저장 완료, 정상 상태 토스트 |
| **Warning** | `yellow-400` | `#FACC15` | 주의 안내, 미확인 항목 강조 |
| **Danger** | `red-500` | `#EF4444` | 삭제 버튼, 오류 토스트 |
| **Neutral-900** | `gray-900` | `#111827` | 본문 텍스트 |
| **Neutral-500** | `gray-500` | `#6B7280` | 보조 텍스트, 플레이스홀더 |
| **Neutral-100** | `gray-100` | `#F3F4F6` | 페이지 배경 |
| **Surface** | `white` | `#FFFFFF` | 카드·모달 배경 |

> TailwindCSS `tailwind.config.js`의 `extend.colors`에 `primary` 키로 등록하여 전역 사용

#### 7.4.2 타이포그래피 (Typography)

| 스타일 | 태그/클래스 | 폰트 크기 | 굵기 | 용도 |
|--------|------------|-----------|------|------|
| Page Title | `h1` | 24px (`text-2xl`) | 700 | 페이지 제목 |
| Section Title | `h2` | 20px (`text-xl`) | 600 | 섹션 제목, 카드 헤더 |
| Card Label | `h3` | 16px (`text-base`) | 600 | 카드 내 소제목 |
| Body | `p` | 14px (`text-sm`) | 400 | 일반 본문 |
| Caption | `span` | 12px (`text-xs`) | 400 | 날짜, 메타 정보 |
| Amount | `span` | 18px (`text-lg`) | 700 | 금액 강조 표시 |

- 기본 폰트 패밀리: `'Pretendard', 'Inter', sans-serif`
- 숫자·금액은 `font-variant-numeric: tabular-nums` 적용으로 정렬 통일

#### 7.4.3 간격 및 레이아웃 (Spacing & Layout)

| 항목 | 값 | 설명 |
|------|-----|------|
| 페이지 최대 너비 | `max-w-6xl` (1152px) | 중앙 정렬 컨테이너 |
| 페이지 좌우 패딩 | `px-4` (모바일) / `px-8` (데스크탑) | 반응형 여백 |
| 카드 내부 패딩 | `p-6` (24px) | 카드 컴포넌트 공통 |
| 컴포넌트 간격 | `gap-4` (16px) ~ `gap-6` (24px) | 그리드·플렉스 간격 |
| 섹션 간격 | `mb-8` (32px) | 주요 섹션 사이 여백 |
| 모서리 둥글기 | `rounded-xl` (12px) | 카드, 버튼, 배지 공통 |

#### 7.4.4 반응형 브레이크포인트 (Responsive Breakpoints)

| 브레이크포인트 | 너비 | 레이아웃 변화 |
|--------------|------|--------------|
| `sm` | 640px | 업로드 영역 패딩 확대 |
| `md` | 768px | 사이드바 표시, 2열 그리드 전환 |
| `lg` | 1024px | 대시보드 3열 카드 레이아웃 |
| `xl` | 1280px | 통계 차트 좌우 2분할 레이아웃 |

---

### 7.5 컴포넌트 스타일 가이드 (Component Style Guide)

#### 7.5.1 버튼 (Button)

| 종류 | 클래스 예시 | 용도 |
|------|------------|------|
| Primary | `bg-primary-500 hover:bg-primary-700 text-white rounded-xl px-5 py-2.5` | 저장, 분석 시작 등 주요 액션 |
| Secondary | `bg-white border border-gray-300 hover:bg-gray-50 text-gray-700 rounded-xl px-5 py-2.5` | 취소, 목록으로 이동 |
| Danger | `bg-red-500 hover:bg-red-600 text-white rounded-xl px-5 py-2.5` | 삭제 확인 |
| Icon Button | `p-2 rounded-lg hover:bg-gray-100 text-gray-500` | 편집·닫기 아이콘 버튼 |

#### 7.5.2 카드 (Card)

```
bg-white rounded-xl shadow-sm border border-gray-100 p-6
```

- 호버 효과가 필요한 목록 카드: `hover:shadow-md transition-shadow duration-200` 추가
- 선택/활성 상태: `ring-2 ring-primary-500`

#### 7.5.3 입력 필드 (Input)

```
w-full border border-gray-300 rounded-lg px-3 py-2 text-sm
focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent
placeholder-gray-400
```

- 오류 상태: `border-red-500 focus:ring-red-500`
- 오류 메시지: `text-red-500 text-xs mt-1`

#### 7.5.4 파일 드롭존 (FileDropzone)

```
border-2 border-dashed border-gray-300 rounded-xl p-10 text-center
hover:border-primary-400 hover:bg-primary-50 transition-colors duration-200
```

- 드래그 오버 상태: `border-primary-500 bg-primary-50`

#### 7.5.5 뱃지 (Badge) — 카테고리 표시

| 카테고리 | 배경 | 텍스트 |
|---------|------|--------|
| 식료품 | `bg-green-100` | `text-green-700` |
| 외식 | `bg-orange-100` | `text-orange-700` |
| 쇼핑 | `bg-pink-100` | `text-pink-700` |
| 교통 | `bg-blue-100` | `text-blue-700` |
| 의료/건강 | `bg-red-100` | `text-red-700` |
| 문화/여가 | `bg-purple-100` | `text-purple-700` |
| 교육 | `bg-yellow-100` | `text-yellow-700` |
| 기타 | `bg-gray-100` | `text-gray-600` |

공통 뱃지 클래스: `inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium`

#### 7.5.6 토스트 알림 (Toast)

| 유형 | 아이콘 | 좌측 보더 색상 | 배경 |
|------|-------|--------------|------|
| 성공 | ✓ (CheckCircle) | `border-l-4 border-green-500` | `bg-white` |
| 오류 | ✗ (XCircle) | `border-l-4 border-red-500` | `bg-white` |
| 정보 | ℹ (Info) | `border-l-4 border-primary-500` | `bg-white` |

- 위치: 화면 우측 하단 `fixed bottom-4 right-4`
- 자동 닫힘: 3초 후 fade-out

---

### 7.6 차트 스타일 가이드 (Chart Style Guide)

| 차트 | 컴포넌트 | 색상 | 비고 |
|------|---------|------|------|
| 월별 막대 차트 | `BarChart` | `fill="#6366F1"` (Primary) | 현재 월 `fill="#4338CA"` 강조 |
| 카테고리 파이 차트 | `PieChart` | 카테고리별 뱃지 색상 계열 적용 | 범례(Legend) 우측 배치 |
| 일별 선 그래프 | `LineChart` | `stroke="#6366F1"`, `strokeWidth={2}` | 데이터 포인트에 `dot` 표시 |

- 공통: `ResponsiveContainer width="100%" height={300}` 사용
- 툴팁(Tooltip): 배경 `bg-white`, 보더 `border-gray-200`, 금액은 `toLocaleString()` 포맷 적용
- 빈 데이터 상태: "데이터가 없습니다" 안내 텍스트를 차트 영역 중앙에 표시

---

## 8. 기술 스택 (Tech Stack)

### 8.1 백엔드

| 기술 | 버전 | 역할 |
|------|------|------|
| Python | 3.11+ | 런타임 |
| FastAPI | 0.110+ | REST API 서버, 자동 Swagger 문서 |
| LangChain | 1.2.15 | LLM 파이프라인 |
| langchain-upstage | 0.7.7 | Upstage Vision LLM OCR |
| SQLite | 내장 | 데이터 저장 |
| SQLAlchemy | 2.0.49 | ORM (SQL Injection 방지) |
| python-multipart | - | 파일 업로드 처리 |

### 8.2 프론트엔드

| 기술 | 버전 | 역할 |
|------|------|------|
| ReactJS | 18+ | UI 컴포넌트 |
| Vite | 5+ | 빌드 도구 |
| TailwindCSS | 3+ | 스타일링 |
| Recharts | 2+ | 통계 차트 |
| Axios | 1.6+ | HTTP 클라이언트 |
| React Router | 6+ | 클라이언트 라우팅 |

### 8.3 인프라

| 기술 | 역할 |
|------|------|
| Git | 버전 관리 |
| GitHub | 원격 저장소 |
| Vercel | 프론트엔드 CI/CD 배포 |

---

## 9. 개발 일정 (Milestones)

### 9.1 개발 우선순위 (Development Priority)

MoSCoW 기법을 기준으로 기능 요구사항(FR)별 우선순위를 정의합니다.

| 우선순위 | 등급 | 기능 요구사항 | 설명 |
|:--------:|------|--------------|------|
| **P0** | Must Have | FR-01 (OCR 업로드·분석), FR-02 (저장·목록 조회) | 제품의 핵심 가치. 미구현 시 서비스 불가 |
| **P1** | Should Have | FR-03 (상세 조회·수동 수정), FR-04 (통계 시각화) | 사용성과 완성도에 직접 영향. 1차 배포 전 필수 |
| **P2** | Could Have | 반응형 UI 최적화, 차트 인터랙션, 토스트·로딩 UX | 품질 향상 요소. 일정 여유 시 포함 |
| **P3** | Won't Have (v1.0) | 회원 인증, 예산 알림, CSV 내보내기, PWA | v1.0 범위 제외 — 향후 로드맵에서 대응 |

#### 기능별 우선순위 매핑

```
P0 ██████████  FR-01 영수증 업로드 + Upstage OCR 분석
P0 ██████████  FR-02 SQLite CRUD + 목록·필터·페이지네이션
P1 ████████░░  FR-03 상세 조회 + 수동 수정 + 삭제
P1 ████████░░  FR-04 월별·카테고리별·일별 통계 차트
P2 ██████░░░░  공통 UX (토스트, 로딩, 반응형, 빈 상태)
P3 ████░░░░░░  Out-of-Scope (인증, 예산, 내보내기 등)
```

---

### 9.2 전체 일정 개요

| 단계 | 기간 | 마일스톤 | 우선순위 포커스 |
|:----:|------|----------|----------------|
| 1 | 1주차 | 환경 세팅 & 설계 확정 | 기반 작업 |
| 2 | 2주차 | 백엔드 MVP | **P0** |
| 3 | 3주차 | 프론트엔드 MVP | **P0 · P1** |
| 4 | 4주차 | 통계 · 연동 · UX | **P1 · P2** |
| 5 | 5주차 | QA · 배포 · 문서화 | 품질 보증 |

---

### 9.3 주차별 세부 태스크

#### 1주차 — 환경 세팅 & 설계 확정

| 일차 | 영역 | 세부 태스크 | 완료 기준 |
|:----:|------|------------|-----------|
| Day 1 | 공통 | Git 저장소 초기화, 브랜치 전략 설정 (`main/develop/feature/*`) | GitHub 원격 저장소 연결 확인 |
| Day 1 | 공통 | 프로젝트 디렉토리 구조 생성 (섹션 12 기준) | 폴더 구조 커밋 완료 |
| Day 2 | 백엔드 | Python 가상환경 구성, `requirements.txt` 작성 | `uvicorn` 실행 확인 |
| Day 2 | 프론트엔드 | Vite + React 프로젝트 생성, TailwindCSS 설정 | `npm run dev` 정상 실행 |
| Day 3 | 백엔드 | SQLAlchemy 모델 정의 (`receipts`, `receipt_items`) | ERD 검토 완료 |
| Day 3 | 백엔드 | Alembic 또는 `Base.metadata.create_all()` 마이그레이션 확인 | DB 파일 생성 및 테이블 확인 |
| Day 4 | 공통 | Upstage API Key 발급 및 `.env` 설정, 연동 테스트 | 샘플 이미지 OCR 응답 수신 확인 |
| Day 5 | 공통 | API 명세 최종 확정 (섹션 5 기준), 팀 리뷰 | Swagger UI에서 엔드포인트 목록 노출 |

**산출물:** 개발환경 구성 완료, DB 스키마 확정, Upstage 연동 검증

---

#### 2주차 — 백엔드 MVP (P0)

| 일차 | 영역 | 세부 태스크 | 완료 기준 |
|:----:|------|------------|-----------|
| Day 1 | 백엔드 | `POST /api/receipts/upload` — 파일 수신, MIME·크기 검증, 이미지 저장 | Postman으로 업로드 성공 확인 |
| Day 2 | 백엔드 | `ocr_service.py` — Upstage Vision LLM 호출, JSON 파싱·정규화 | 6개 필드 추출 확인 (FR-01-4) |
| Day 2 | 백엔드 | OCR 실패 시 에러 핸들러 구현 (`UPLOAD_FAILED` 코드 반환) | 잘못된 파일 업로드 시 에러 응답 확인 |
| Day 3 | 백엔드 | `receipt_service.py` — DB 저장 로직 (receipts + receipt_items 트랜잭션) | 업로드 후 DB 레코드 생성 확인 |
| Day 3 | 백엔드 | `GET /api/receipts` — 목록 조회, 필터(카테고리·날짜·키워드), 페이지네이션 | 필터 파라미터별 결과 검증 |
| Day 4 | 백엔드 | `GET /api/receipts/{id}` — 상세 조회 (items 포함) | receipt + items 배열 반환 확인 |
| Day 4 | 백엔드 | `PUT /api/receipts/{id}` — 영수증 수정 | 수정 후 DB 반영 확인 |
| Day 5 | 백엔드 | `DELETE /api/receipts/{id}` — DB 삭제 + 이미지 파일 삭제 | 삭제 후 파일·레코드 미존재 확인 |
| Day 5 | 백엔드 | `GET /api/stats/summary`, `GET /api/categories` 구현 | 통계 집계 결과 반환 확인 |

**산출물:** 전체 REST API 완성, Swagger 문서 자동 생성

---

#### 3주차 — 프론트엔드 MVP (P0 · P1)

| 일차 | 영역 | 세부 태스크 | 완료 기준 |
|:----:|------|------------|-----------|
| Day 1 | 프론트엔드 | React Router 설정, `Navbar` 공통 레이아웃 구성 | 5개 라우트 정상 이동 확인 |
| Day 1 | 프론트엔드 | Axios 인스턴스 설정 (`baseURL`, 인터셉터, 에러 핸들링) | API 호출 함수 모듈 완성 |
| Day 2 | 프론트엔드 | `/upload` — `FileDropzone` (드래그앤드롭·클릭), `UploadPreview` 구현 | 파일 선택 → 미리보기 표시 확인 |
| Day 2 | 프론트엔드 | `/upload` — `ProgressBar`, `AnalysisResult` 구현, OCR API 연동 | 분석 완료 후 추출 데이터 화면 표시 |
| Day 3 | 프론트엔드 | `/receipts` — `FilterBar`, `ReceiptTable`, `Pagination` 구현 | 필터·페이지 이동 동작 확인 |
| Day 3 | 프론트엔드 | 카테고리 뱃지 색상 적용, 금액 `toLocaleString()` 포맷 | 목록 UI 디자인 가이드 일치 확인 |
| Day 4 | 프론트엔드 | `/receipts/:id` — `ImageViewer` (라이트박스), `ReceiptForm` 수정 폼 | 이미지 확대·필드 수정 저장 확인 |
| Day 4 | 프론트엔드 | `/receipts/:id` — `ItemEditor` (항목 추가·삭제·합계 재계산) | 항목 CRUD 후 합계 자동 반영 확인 |
| Day 5 | 프론트엔드 | `Toast` 알림 컴포넌트 구현 (성공·오류·3초 자동 닫힘) | 저장·삭제 시 토스트 노출 확인 |
| Day 5 | 프론트엔드 | 삭제 확인 다이얼로그, 로딩 스피너 공통 처리 | 전체 액션 로딩·결과 피드백 확인 |

**산출물:** 업로드·목록·상세 화면 완성, P0 기능 E2E 동작 검증

---

#### 4주차 — 통계 · 연동 · UX (P1 · P2)

| 일차 | 영역 | 세부 태스크 | 완료 기준 |
|:----:|------|------------|-----------|
| Day 1 | 프론트엔드 | `/stats` — `MonthlyBarChart` (최근 6개월 막대 차트) | Recharts 렌더링 및 실제 데이터 연동 확인 |
| Day 1 | 프론트엔드 | `/stats` — `CategoryPieChart` (카테고리별 비율) | 범례·비율(%) 표시 확인 |
| Day 2 | 프론트엔드 | `/stats` — `DailyLineChart` (일별 지출 추이) | 선택 월 데이터 필터 적용 확인 |
| Day 2 | 프론트엔드 | `/stats` — `DateRangePicker` 필터와 차트 연동 | 기간 변경 시 차트 즉시 갱신 확인 |
| Day 3 | 프론트엔드 | `/` — `SummaryCard` (이번 달 총 지출, 최다 카테고리) | 통계 API 데이터 정상 표시 확인 |
| Day 3 | 프론트엔드 | `/` — `RecentReceiptList` (최근 5건) | 목록 클릭 시 상세 페이지 이동 확인 |
| Day 4 | 공통 | 백엔드 CORS 설정 확인, 프론트엔드 `proxy` 또는 배포 URL 연동 | 전 화면 API 연동 E2E 통과 |
| Day 4 | 프론트엔드 | 빈 데이터 상태 UI ("데이터가 없습니다" 안내), 차트 툴팁 스타일 적용 | 데이터 0건 상태 UI 깨짐 없음 확인 |
| Day 5 | 공통 | 반응형 레이아웃 점검 (모바일 768px 이하) | 주요 화면 모바일 레이아웃 이상 없음 |
| Day 5 | 공통 | 전체 UX 리뷰 — 피드백 메시지, 버튼 레이블, 접근성 점검 | P2 UX 체크리스트 항목 완료 |

**산출물:** 전체 화면 구현 완료, 백-프론트 완전 연동

---

#### 5주차 — QA · 배포 · 문서화

| 일차 | 영역 | 세부 태스크 | 완료 기준 |
|:----:|------|------------|-----------|
| Day 1 | QA | 샘플 영수증 10종으로 OCR 정확도 검증 | 인식 정확도 ≥ 90% 확인 (FR 성공 지표) |
| Day 1 | QA | 전체 API 엔드포인트 정상·오류 케이스 테스트 | Postman 컬렉션 전 항목 통과 |
| Day 2 | QA | 프론트엔드 주요 시나리오 E2E 테스트 (업로드→저장→수정→삭제→통계) | 핵심 플로우 오류 0건 |
| Day 2 | QA | 파일 크기 초과(10MB+), 비허용 포맷 업로드 예외 처리 확인 | 오류 메시지 정상 노출 확인 |
| Day 3 | 배포 | Vercel 프로젝트 연결, 환경변수(`UPSTAGE_API_KEY` 등) 설정 | Vercel Preview URL 정상 동작 |
| Day 3 | 배포 | `main` 브랜치 Push → Vercel 자동 빌드·배포 파이프라인 확인 | CI/CD 자동 배포 성공 |
| Day 4 | 버그 수정 | QA에서 발견된 버그 우선순위 분류 및 P0·P1 버그 수정 | 크리티컬 버그 0건 상태 |
| Day 5 | 문서화 | `README.md` 작성 (로컬 실행 방법, 환경변수 설명) | 신규 개발자 온보딩 가능 수준 |
| Day 5 | 문서화 | PRD 최종 업데이트, 배포 URL 기록 | v1.0.0 릴리즈 태그 생성 |

**산출물:** 프로덕션 배포 완료, README·PRD 문서 최종본

---

### 9.4 완료 기준 체크리스트 (Definition of Done)

| 항목 | 기준 |
|------|------|
| 기능 구현 | 해당 FR의 수락 기준(Acceptance Criteria) 100% 충족 |
| 코드 품질 | feature 브랜치 → develop PR 머지 후 main 반영 |
| 성능 | OCR 처리 ≤ 10초, 목록 API ≤ 1초 응답 (섹션 4.1 기준) |
| 보안 | API Key 클라이언트 미노출, 파일 업로드 화이트리스트 검증 완료 |
| UI | 디자인 가이드(섹션 7.4~7.6) 준수, 모바일 레이아웃 이상 없음 |
| 배포 | Vercel 자동 배포 파이프라인 정상 동작 확인 |

---

## 10. 리스크 관리 (Risk Management)

| 리스크 | 발생 가능성 | 영향도 | 대응 방안 |
|--------|------------|--------|-----------|
| Upstage API 인식률 저조 | 중 | 높음 | 수동 수정 UI 필수 제공, 프롬프트 튜닝 |
| 이미지 품질 불량 | 높음 | 중 | 업로드 전 해상도/크기 가이드 안내 |
| API 응답 지연 (10초 초과) | 중 | 중 | 타임아웃 설정, 사용자에게 진행 상태 표시 |
| SQLite 동시접속 한계 | 낮음 | 낮음 | v1.0은 단일 사용자 가정, v2에서 PostgreSQL 전환 |

---

## 11. 향후 확장 로드맵 (Future Roadmap)

| 버전 | 기능 |
|------|------|
| v1.1 | AI 카테고리 자동 분류 (LLM 기반 태깅) |
| v1.2 | Excel/CSV 내보내기, 월별 예산 설정 |
| v2.0 | JWT 다중 사용자, PostgreSQL, AI 소비 리포트 |
| v3.0 | 모바일 앱 (PWA), 은행 API 연동 |



## 12. 프로젝트 구조 (Project Structure)

```
claude_upstage_ocr/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI 앱 진입점 및 CORS 설정
│   │   ├── config.py               # 환경변수, 상수 설정
│   │   ├── database.py             # SQLAlchemy 엔진 및 세션 관리
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── receipt.py          # receipts 테이블 ORM 모델
│   │   │   └── receipt_item.py     # receipt_items 테이블 ORM 모델
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── receipt.py          # 영수증 요청/응답 Pydantic 스키마
│   │   │   └── stats.py            # 통계 응답 Pydantic 스키마
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── receipts.py         # /api/receipts 엔드포인트
│   │   │   ├── stats.py            # /api/stats 엔드포인트
│   │   │   └── categories.py       # /api/categories 엔드포인트
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── ocr_service.py      # Upstage Vision LLM OCR 연동 로직
│   │   │   └── receipt_service.py  # 영수증 CRUD 비즈니스 로직
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── file_utils.py       # 파일 업로드 검증 및 저장 유틸
│   ├── uploads/                    # 업로드된 영수증 이미지 저장 디렉토리
│   ├── receipts.db                 # SQLite DB 파일
│   ├── requirements.txt
│   └── .env                        # UPSTAGE_API_KEY 등 환경변수
├── frontend/
│   ├── public/
│   │   └── favicon.ico
│   ├── src/
│   │   ├── main.jsx                # React 앱 진입점
│   │   ├── App.jsx                 # React Router 라우트 설정
│   │   ├── api/
│   │   │   ├── axios.js            # Axios 인스턴스 및 인터셉터 설정
│   │   │   ├── receipts.js         # 영수증 관련 API 호출 함수
│   │   │   ├── stats.js            # 통계 관련 API 호출 함수
│   │   │   └── categories.js       # 카테고리 API 호출 함수
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx       # `/`         메인 대시보드
│   │   │   ├── Upload.jsx          # `/upload`   영수증 업로드
│   │   │   ├── ReceiptList.jsx     # `/receipts` 지출 내역 목록
│   │   │   ├── ReceiptDetail.jsx   # `/receipts/:id` 상세/수정
│   │   │   └── Stats.jsx           # `/stats`    통계 분석
│   │   ├── components/
│   │   │   ├── common/
│   │   │   │   ├── Navbar.jsx          # 공통 네비게이션 바
│   │   │   │   ├── Pagination.jsx      # 페이지네이션 컴포넌트
│   │   │   │   └── Toast.jsx           # 성공/오류 토스트 알림
│   │   │   ├── dashboard/
│   │   │   │   ├── SummaryCard.jsx         # 이번 달 총 지출 요약 카드
│   │   │   │   └── RecentReceiptList.jsx   # 최근 영수증 목록
│   │   │   ├── upload/
│   │   │   │   ├── FileDropzone.jsx        # 드래그앤드롭 업로드 영역
│   │   │   │   ├── UploadPreview.jsx       # 업로드 전 이미지 미리보기
│   │   │   │   ├── ProgressBar.jsx         # AI 분석 진행 상태 표시
│   │   │   │   └── AnalysisResult.jsx      # OCR 분석 결과 표시
│   │   │   ├── receipts/
│   │   │   │   ├── FilterBar.jsx           # 날짜·카테고리·키워드 필터
│   │   │   │   ├── ReceiptTable.jsx        # 영수증 목록 테이블
│   │   │   │   ├── ImageViewer.jsx         # 원본 이미지 라이트박스
│   │   │   │   ├── ReceiptForm.jsx         # 영수증 정보 수정 폼
│   │   │   │   └── ItemEditor.jsx          # 구매 항목 추가/삭제 에디터
│   │   │   └── charts/
│   │   │       ├── MonthlyBarChart.jsx     # 월별 지출 막대 차트
│   │   │       ├── CategoryPieChart.jsx    # 카테고리별 파이 차트
│   │   │       └── DailyLineChart.jsx      # 일별 지출 추이 선 그래프
│   │   └── styles/
│   │       └── index.css               # TailwindCSS 진입점
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── package.json
├── .gitignore
└── README.md
```

### 12.1 디렉토리 설계 원칙

| 레이어 | 위치 | 역할 |
|--------|------|------|
| **routers** | `backend/app/routers/` | HTTP 요청 수신 및 응답 반환만 담당, 비즈니스 로직 포함 금지 |
| **services** | `backend/app/services/` | 비즈니스 로직 및 외부 API(Upstage) 연동 집중 |
| **models** | `backend/app/models/` | SQLAlchemy ORM 테이블 정의 |
| **schemas** | `backend/app/schemas/` | Pydantic 입·출력 유효성 검사 스키마 |
| **pages** | `frontend/src/pages/` | 라우트 단위 페이지 컴포넌트 (데이터 패칭 담당) |
| **components** | `frontend/src/components/` | 재사용 가능한 UI 컴포넌트 (순수 표현 위주) |
| **api** | `frontend/src/api/` | Axios 기반 API 호출 함수 모음 (페이지 컴포넌트에서 import) |

---

*AI 영수증 지출 관리 시스템 PRD v1.0.0 — 2026-04-12*
