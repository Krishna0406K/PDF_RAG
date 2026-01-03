import uuid
import os
from pathlib import Path
from fastapi import UploadFile

UPLOAD_DIR = Path("../notebooks")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

def upload_files(file: UploadFile) -> Path:
    if not file.filename.endswith(".pdf"):
        raise ValueError("Only pdf files are supported")
    file_id = uuid.uuid4().hex
    file_path = UPLOAD_DIR / f"{file_id}_{file.filename}"

    with open(file_path, 'wb') as f:
        f.write(file.file.read())


    return file_path