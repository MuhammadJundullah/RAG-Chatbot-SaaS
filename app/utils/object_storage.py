import boto3
from typing import Optional
from botocore.config import Config
from urllib.parse import urlparse

from app.core.config import settings


def _client():
    return boto3.client(
        "s3",
        endpoint_url=settings.S3_ENDPOINT_URL,
        region_name=settings.S3_REGION_NAME,
        aws_access_key_id=settings.S3_AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.S3_AWS_SECRET_ACCESS_KEY,
        config=Config(signature_version="s3v4"),
    )


def upload_object(key: str, content: bytes, content_type: Optional[str] = None) -> None:
    extra_args = {"ContentType": content_type} if content_type else {}
    _client().put_object(Bucket=settings.S3_BUCKET_NAME, Key=key, Body=content, **extra_args)


def download_object(key: str) -> bytes:
    response = _client().get_object(Bucket=settings.S3_BUCKET_NAME, Key=key)
    return response["Body"].read()


def delete_object(key: str) -> None:
    _client().delete_object(Bucket=settings.S3_BUCKET_NAME, Key=key)


def _storage_base_url() -> str:
    return (
        settings.PUBLIC_S3_BASE_URL
        or f"{settings.S3_ENDPOINT_URL.rstrip('/')}/{settings.S3_BUCKET_NAME}"
    ).rstrip("/")


def presigned_object_url(reference: str) -> str:
    """Turn a bucket key or legacy direct bucket URL into a temporary GET URL."""
    base_url = _storage_base_url()
    if reference.startswith(f"{base_url}/"):
        key = reference[len(base_url) + 1:].split("?", 1)[0]
    elif not urlparse(reference).scheme and reference.startswith(("uploads/", "documents/")):
        key = reference
    else:
        return reference

    return _client().generate_presigned_url(
        "get_object",
        Params={"Bucket": settings.S3_BUCKET_NAME, "Key": key},
        ExpiresIn=settings.S3_PRESIGNED_URL_EXPIRES_IN,
    )
