from fastapi import APIRouter
from fastapi.responses import JSONResponse
from app.routes.upload import invoice_db

router = APIRouter()

@router.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: str):
    if invoice_id in invoice_db:
        return JSONResponse(content=invoice_db[invoice_id])
    return JSONResponse(content={"error": "Invoice not found"}, status_code=404)
