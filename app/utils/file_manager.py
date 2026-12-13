import asyncio
import logging
import os
import uuid
from typing import Optional
from urllib.parse import urlparse

from fastapi import UploadFile

from app.core.config import settings
from app.utils.object_storage import delete_object, public_object_url, upload_object


def _object_key_from_upload_dir(upload_dir: str, filename: str) -> str:
    category = os.path.basename(upload_dir.rstrip("/"))
    extension = os.path.splitext(filename)[1].lower()
    return f"uploads/{category}/{uuid.uuid4()}{extension}"


async def save_uploaded_bytes(
    content: bytes,
    filename: str,
    upload_dir: str,
    content_type: Optional[str] = None,
) -> str:
    key = _object_key_from_upload_dir(upload_dir, filename)
    await asyncio.to_thread(upload_object, key, content, content_type)
    return public_object_url(key)


async def save_uploaded_file(file: UploadFile, upload_dir: str) -> str:
    if not file.filename:
        raise ValueError("No file name provided.")

    try:
        content = await file.read()
        return await save_uploaded_bytes(
            content,
            file.filename,
            upload_dir,
            file.content_type,
        )
    except Exception:
        logging.exception("Failed to upload file %s to object storage", file.filename)
        raise


async def delete_uploaded_file(file_url: Optional[str]) -> None:
    if not file_url:
        return

    parsed = urlparse(file_url)
    public_base = (settings.PUBLIC_S3_BASE_URL or f"{settings.S3_ENDPOINT_URL.rstrip('/')}/{settings.S3_BUCKET_NAME}").rstrip("/")
    if file_url.startswith(f"{public_base}/"):
        key = file_url[len(public_base) + 1:]
    elif not parsed.scheme and file_url.startswith("uploads/"):
        key = file_url
    else:
        # Ignore legacy local paths and URLs that are not owned by this bucket.
        return

    try:
        await asyncio.to_thread(delete_object, key)
    except Exception:
        logging.exception("Failed to delete object %s from storage", key)
