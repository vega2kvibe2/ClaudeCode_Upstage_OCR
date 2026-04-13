import os
import uuid
from fastapi import HTTPException, UploadFile

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "pdf"}
ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "application/pdf"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


def validate_file(file: UploadFile) -> None:
    """MIME 타입 및 확장자 이중 검증 (화이트리스트 방식)"""
    if file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=400,
            detail={
                "success": False,
                "error": {
                    "code": "INVALID_FILE_TYPE",
                    "message": "허용되지 않는 파일 형식입니다. JPG, PNG, PDF만 업로드 가능합니다.",
                },
            },
        )

    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in (file.filename or "") else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail={
                "success": False,
                "error": {
                    "code": "INVALID_FILE_EXTENSION",
                    "message": f"허용되지 않는 확장자입니다. (받은 값: .{ext})",
                },
            },
        )


async def save_upload_file(file: UploadFile, upload_dir: str = "uploads") -> str:
    """파일을 uploads/ 디렉토리에 UUID 파일명으로 저장 후 경로 반환"""
    os.makedirs(upload_dir, exist_ok=True)

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail={
                "success": False,
                "error": {
                    "code": "FILE_TOO_LARGE",
                    "message": "파일 크기가 10MB를 초과합니다.",
                },
            },
        )

    ext = file.filename.rsplit(".", 1)[-1].lower()
    filename = f"{uuid.uuid4()}.{ext}"
    file_path = os.path.join(upload_dir, filename)

    with open(file_path, "wb") as f:
        f.write(content)

    return file_path


def delete_file(file_path: str) -> None:
    """파일 경로가 존재하면 삭제"""
    if file_path and os.path.exists(file_path):
        os.remove(file_path)
