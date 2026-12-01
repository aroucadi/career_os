"""
CareerOS Security Guardrails & Regression Tests
================================================
Verifies SSRF blocking against private subnets and link-local cloud metadata,
as well as directory traversal containment on document viewing endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from api.main import app
from engine.url_ingest import UniversalURLIngester

client = TestClient(app)


def test_ssrf_blocks_metadata_ip():
    """Verifies that requests targeting GCP/AWS metadata IP (169.254.169.254) are rejected."""
    is_safe, reason = UniversalURLIngester.validate_url_security("http://169.254.169.254/computeMetadata/v1/")
    assert is_safe is False
    assert "forbidden" in reason.lower()


def test_ssrf_blocks_loopback_and_private_ips():
    """Verifies that requests targeting localhost and RFC 1918 subnets are blocked."""
    is_safe_local, reason_local = UniversalURLIngester.validate_url_security("http://localhost:8080/secret")
    assert is_safe_local is False

    is_safe_ip, reason_ip = UniversalURLIngester.validate_url_security("http://127.0.0.1:8000/internal")
    assert is_safe_ip is False
    assert "forbidden" in reason_ip.lower()

    is_safe_priv, reason_priv = UniversalURLIngester.validate_url_security("http://192.168.1.1/admin")
    assert is_safe_priv is False
    assert "forbidden" in reason_priv.lower()


def test_ssrf_ingest_raises_value_error():
    """Verifies that ingest_url raises ValueError when given an unsafe internal URL."""
    with pytest.raises(ValueError, match="SSRF Protection Error"):
        UniversalURLIngester.ingest_url("http://169.254.169.254/latest/meta-data/")


def test_path_traversal_document_escape():
    """Verifies that path traversal escaping root directory returns HTTP 403."""
    res_html = client.get("/api/documents/view-html", params={"path": "../../outside_document.html"})
    assert res_html.status_code == 403

    res_pdf = client.get("/api/documents/download-pdf", params={"path": "../../outside_document.pdf"})
    assert res_pdf.status_code == 403


def test_path_traversal_hidden_file():
    """Verifies that attempting to access hidden/dot files returns HTTP 403."""
    res = client.get("/api/documents/download-pdf", params={"path": ".env.pdf"})
    assert res.status_code == 403
