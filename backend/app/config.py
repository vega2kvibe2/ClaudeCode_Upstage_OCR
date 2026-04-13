from pydantic_settings import BaseSettings
from typing import List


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

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
