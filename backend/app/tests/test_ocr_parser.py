from app.ocr_parser import extract_invoice_data

def test_invoice_parser():
    result = extract_invoice_data("sample_invoices/sample1.pdf")
    assert result["invoice_number"] != "Not Found"
    assert result["date"] != "Not Found"
