from fastapi import UploadFile
from ingestion.file_handler import upload_files
from ingestion.loader import load_pdf
from ingestion.splitter import split_documents

def ingest_pdf(file: UploadFile):

    file_path = upload_files(file)
    documents = load_pdf(file_path)
    chunks = split_documents(documents)

    return chunks