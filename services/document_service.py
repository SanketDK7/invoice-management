import hashlib


ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}


def sha256_bytes(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def validate_upload(filename: str, content: bytes, max_size_mb: int = 15) -> list[str]:
    from pathlib import Path

    issues = []
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        issues.append("Only JPG, JPEG, PNG, and PDF files are accepted.")
    if not content:
        issues.append("The uploaded file is empty.")
    if len(content) > max_size_mb * 1024 * 1024:
        issues.append(f"File exceeds the {max_size_mb} MB limit.")
    return issues
