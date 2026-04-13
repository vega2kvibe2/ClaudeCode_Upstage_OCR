import json
from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    upstage_api_key: str = ""
    upload_dir: str = "uploads"
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_extensions: List[str] = ["jpg", "jpeg", "png", "pdf"]
    allowed_mime_types: List[str] = [
        "image/jpeg",
        "image/png",
        "application/pdf",
    ]

    # CORS 허용 출처 — 쉼표 구분 문자열 또는 JSON 배열 형식 모두 허용
    # 개발: 기본값 사용 (localhost)
    # 운영: ALLOWED_ORIGINS="https://app.vercel.app,https://www.myapp.com"
    allowed_origins: str = "http://localhost:5173,http://localhost:3000"

    @property
    def cors_origins(self) -> List[str]:
        """'url1,url2' 또는 '["url1","url2"]' → ['url1', 'url2']"""
        v = self.allowed_origins.strip()
        if v.startswith("["):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                pass
        return [o.strip() for o in v.split(",") if o.strip()]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
