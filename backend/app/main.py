from fastapi import FastAPI
from app.routes import upload, invoice_display

app = FastAPI(title="InvoiceIntel")

app.include_router(upload.router)
app.include_router(invoice_display.router)
