import os
import uuid
from fastapi import UploadFile, HTTPException
from app.core.config import settings

ALLOWED_IMAGES = {"image/jpeg", "image/png", "image/gif", "image/webp"}
ALLOWED_FILES = {"application/pdf", "video/mp4", "application/zip"}

def save_file(file: UploadFile, folder: str) -> str:
    upload_path = os.path.join(settings.UPLOAD_DIR, folder)
    os.makedirs(upload_path, exist_ok=True)

    ext = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    file_path = os.path.join(upload_path, filename)

    content = file.file.read()

    if len(content) > settings.MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File too large. Max 10MB allowed.")

    with open(file_path, "wb") as f:
        f.write(content)

    return f"{folder}/{filename}"

def delete_file(file_path: str):
    full_path = os.path.join(settings.UPLOAD_DIR, file_path)
    if os.path.exists(full_path):
        os.remove(full_path)