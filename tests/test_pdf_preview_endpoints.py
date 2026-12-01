"""
CareerOS A4 PDF Serving & Document Preview Test Suite
=====================================================
Verifies the Release 2.2 document endpoints (SPEC-0044 / SPEC-0045):
1. In-browser inline PDF rendering (/api/documents/download-pdf).
2. Rendered HTML resume view for canvas preview (/api/documents/view-html).
3. 404 handling on missing files.
"""

import pytest
from pathlib import Path
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_pdf_serving_endpoint():
    """Verifies that download-pdf endpoint serves PDF files inline with application/pdf header."""
    resumes_dir = Path("resumes/tailored")
    # Prefer committed reference PDFs over dynamic test artifacts
    real_pdfs = [p for p in resumes_dir.glob("*.pdf") if not p.name.startswith("ats_tailored_")]
    pdfs = real_pdfs if real_pdfs else list(resumes_dir.glob("*.pdf"))

    if pdfs:
        test_pdf = pdfs[0]
        res = client.get(f"/api/documents/download-pdf?path={test_pdf.as_posix()}")
        assert res.status_code == 200
        assert "application/pdf" in res.headers["content-type"]
        assert "inline" in res.headers.get("content-disposition", "")
        assert len(res.content) > 1000
        assert b"%PDF" in res.content[:10]

def test_pdf_serving_404():
    """Verifies 404 response on nonexistent PDF."""
    res = client.get("/api/documents/download-pdf?path=nonexistent_file_xyz.pdf")
    assert res.status_code == 404

def test_html_view_endpoint():
    """Verifies that view-html endpoint serves HTML resumes with text/html header."""
    resumes_dir = Path("resumes/tailored")
    real_htmls = [h for h in resumes_dir.glob("*.html") if not h.name.startswith("ats_tailored_")]
    htmls = real_htmls if real_htmls else list(resumes_dir.glob("*.html"))

    if htmls:
        test_html = htmls[0]
        res = client.get(f"/api/documents/view-html?path={test_html.as_posix()}")
        assert res.status_code == 200
        assert "text/html" in res.headers["content-type"]
        assert len(res.content) > 500
        assert b"<html" in res.content.lower()
