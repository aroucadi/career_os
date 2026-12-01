"""
CareerOS ATS Audit & Surgical Diff Studio Integration Tests
===========================================================
Verifies end-to-end ATS score computation, truth-grounded diff generation,
and 1-click tailored PDF compilation.
"""

import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

SAMPLE_RESUME = """
# Senior Software Architect
Experienced technology leader with 12+ years of expertise.
- Led development of scalable microservices using Python, FastAPI, and Docker.
- Managed engineering teams and reduced incident resolution time by 45%.
- Implemented PostgreSQL database optimizations resulting in $120k annual cloud savings.
- Delivered CI/CD automation pipelines across AWS cloud infrastructure.
"""

SAMPLE_JD = """
# Principal Cloud & AI Architect
We are seeking an executive-level Principal Cloud & AI Architect to lead our platform modernization.
Requirements:
- 10+ years experience in Cloud Architecture, AWS, Kubernetes, and Docker.
- Proven track record with Python, FastAPI, Microservices, and GraphQL.
- Strong leadership in CI/CD automation, Security, and Governance.
- Experience delivering LLM and Agentic AI workflows at scale.
"""


def test_ats_score_endpoint_validation():
    """Verifies that short/empty inputs return HTTP 400."""
    res = client.post("/api/audit/ats-score", json={"resume_text": "short", "jd_text": "short"})
    assert res.status_code == 400


def test_ats_score_endpoint_success():
    """Verifies complete ATS scoring with category breakdowns and keyword matching."""
    res = client.post("/api/audit/ats-score", json={
        "resume_text": SAMPLE_RESUME,
        "jd_text": SAMPLE_JD,
        "target_role": "Principal Cloud Architect"
    })
    assert res.status_code == 200
    data = res.json()
    assert "overall_score" in data
    assert 0.0 <= data["overall_score"] <= 100.0
    assert len(data["category_scores"]) == 4
    assert len(data["matched_keywords"]) > 0
    assert "summary" in data


def test_diff_generation_endpoint():
    """Verifies Truth-Guarded diff generation and projected score uplift."""
    res = client.post("/api/audit/diff", json={
        "resume_text": SAMPLE_RESUME,
        "jd_text": SAMPLE_JD,
        "target_role": "Principal Cloud Architect"
    })
    assert res.status_code == 200
    data = res.json()
    assert data["total_diffs"] > 0
    assert data["ats_score_projected"] >= data["ats_score_before"]
    
    first_diff = data["diffs"][0]
    assert "original" in first_diff
    assert "proposed" in first_diff
    assert "grounding_source" in first_diff
    assert first_diff["accepted"] is True


def test_compile_endpoint():
    """Verifies applying accepted diffs and generating compiled PDF/HTML assets."""
    # First get diffs
    diff_res = client.post("/api/audit/diff", json={
        "resume_text": SAMPLE_RESUME,
        "jd_text": SAMPLE_JD
    })
    diffs = diff_res.json()["diffs"]

    # Compile with diffs
    compile_res = client.post("/api/audit/compile", json={
        "original_resume": SAMPLE_RESUME,
        "accepted_diffs": diffs,
        "candidate_name": "Test Candidate",
        "target_role": "Principal Cloud Architect",
        "template_version": "v15"
    })
    from pathlib import Path
    try:
        assert compile_res.status_code == 200
        comp_data = compile_res.json()
        assert comp_data["status"] == "success"
        assert comp_data["pdf_filename"].endswith(".pdf")
        assert "/api/documents/download-pdf" in comp_data["download_url"]
        assert comp_data["total_bullets_applied"] > 0
    finally:
        if compile_res.status_code == 200 and "comp_data" in locals():
            pdf_file = Path("resumes/tailored") / comp_data["pdf_filename"]
            html_file = pdf_file.with_suffix(".html")
            pdf_file.unlink(missing_ok=True)
            html_file.unlink(missing_ok=True)
