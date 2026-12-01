"""
CareerOS Funnel Telemetry Integration Tests
===========================================
Verifies that client funnel events are validated, sanitized of PII,
persisted to storage/telemetry.jsonl, and aggregated into Innovation Accounting metrics.
"""

import pytest
from fastapi.testclient import TestClient
from api.main import app
from engine.telemetry.tracker import TelemetryTracker

client = TestClient(app)


def test_telemetry_event_logging():
    """Verifies that standard funnel events are logged successfully."""
    payload = {
        "event": "onboarding_started",
        "session_id": "test_session_123",
        "step_name": "landing_page",
        "properties": {"referrer": "direct", "screen": "desktop"}
    }
    response = client.post("/api/telemetry/event", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "recorded"
    assert data["event"] == "onboarding_started"


def test_telemetry_pii_redaction():
    """Verifies that accidental PII fields are sanitized before writing to disk."""
    payload = {
        "event": "setup_completed",
        "session_id": "test_session_pii",
        "properties": {
            "candidate_email": "confidential@enterprise.com",
            "phone_number": "+33600000000",
            "safe_metric": 42
        }
    }
    response = client.post("/api/telemetry/event", json=payload)
    assert response.status_code == 200

    recent = client.get("/api/telemetry/recent?limit=5").json()
    matched = [e for e in recent if e.get("session_id") == "test_session_pii"]
    assert len(matched) > 0
    props = matched[0]["properties"]
    assert props["candidate_email"] == "[REDACTED]"
    assert props["phone_number"] == "[REDACTED]"
    assert props["safe_metric"] == 42


def test_funnel_summary_metrics():
    """Verifies conversion rates and activation summary aggregation."""
    # Emit sequential events for a complete journey
    sid = "test_funnel_user_88"
    client.post("/api/telemetry/event", json={"event": "onboarding_started", "session_id": sid})
    client.post("/api/telemetry/event", json={"event": "setup_completed", "session_id": sid})
    client.post("/api/telemetry/event", json={"event": "aha_moment_reached", "session_id": sid})
    client.post("/api/telemetry/event", json={"event": "pdf_exported", "session_id": sid})

    summary_res = client.get("/api/telemetry/summary")
    assert summary_res.status_code == 200
    summary = summary_res.json()
    assert summary["total_events"] >= 4
    assert summary["onboarding_started_count"] >= 1
    assert summary["aha_moment_reached_count"] >= 1
    assert summary["pdf_exported_count"] >= 1
    assert summary["activation_rate"] > 0.0
    assert summary["export_completion_rate"] > 0.0
