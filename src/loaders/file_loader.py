from pathlib import Path
from typing import Iterable, List

from src.utils.config import SUPPORTED_EXTENSIONS


def normalize_uploaded_files(files: Iterable) -> List[dict]:
    normalized = []
    for item in files:
        file_name = getattr(item, "name", "unknown")
        ext = Path(file_name).suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue
        content = item.read() if hasattr(item, "read") else b""
        normalized.append({"name": file_name, "extension": ext, "bytes": content})
    return normalized


def validate_local_file(path: str) -> bool:
    file_path = Path(path)
    return file_path.exists() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
