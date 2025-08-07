from fastapi import APIRouter, File, UploadFile
import shutil, uuid, os
from app.ocr_parser import extract_invoice_data

router = APIRouter()

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

invoice_db = {}

@router.post("/invoices")
async def upload_invoice(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"
    
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    extracted_data = extract_invoice_data(file_path)
    invoice_db[file_id] = extracted_data
    return {"id": file_id, "extracted_data": extracted_data}
