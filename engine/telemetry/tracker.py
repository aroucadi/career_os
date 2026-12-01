"""
CareerOS Privacy-First Funnel Telemetry Engine
==============================================
Records local-first, zero-PII user journey and activation events
to support Innovation Accounting and verified conversion funnels.
"""

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field

_ROOT_DIR = Path(__file__).resolve().parent.parent.parent
_STORAGE_DIR = _ROOT_DIR / "storage"
_TELEMETRY_FILE = _STORAGE_DIR / "telemetry.jsonl"

VALID_FUNNEL_EVENTS = {
    "onboarding_started",
    "onboarding_step_completed",
    "setup_completed",
    "aha_moment_reached",
    "diff_action",
    "pdf_exported",
    "session_resumed"
}


class TelemetryEvent(BaseModel):
    event: str = Field(description="Standard funnel event name")
    session_id: Optional[str] = Field(default_factory=lambda: f"anon_{uuid.uuid4().hex[:12]}")
    step_name: Optional[str] = None
    step_number: Optional[int] = None
    latency_ms: Optional[int] = None
    properties: Dict[str, Any] = Field(default_factory=dict)
    timestamp: Optional[str] = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class FunnelSummary(BaseModel):
    total_events: int
    unique_sessions: int
    onboarding_started_count: int
    setup_completed_count: int
    aha_moment_reached_count: int
    pdf_exported_count: int
    activation_rate: float
    export_completion_rate: float


class TelemetryTracker:
    """Atomic append-only telemetry manager."""

    @classmethod
    def _ensure_storage(cls):
        _STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        if not _TELEMETRY_FILE.exists():
            _TELEMETRY_FILE.touch()

    @classmethod
    def log_event(cls, event_data: TelemetryEvent) -> Dict[str, Any]:
        """Atomically appends an event to the local telemetry log."""
        cls._ensure_storage()
        
        record = event_data.model_dump() if hasattr(event_data, "model_dump") else event_data.dict()
        if not record.get("timestamp"):
            record["timestamp"] = datetime.now(timezone.utc).isoformat()

        # Sanitize any accidental PII (email, phone, real name)
        sanitized_props = {}
        for k, v in record.get("properties", {}).items():
            if any(p in k.lower() for p in ["email", "phone", "address", "token", "key", "password"]):
                sanitized_props[k] = "[REDACTED]"
            else:
                sanitized_props[k] = v
        record["properties"] = sanitized_props

        line = json.dumps(record, ensure_ascii=False)
        with open(_TELEMETRY_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

        return record

    @classmethod
    def get_events(cls, limit: int = 100) -> List[Dict[str, Any]]:
        """Returns the most recent events."""
        cls._ensure_storage()
        events = []
        try:
            with open(_TELEMETRY_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
                for line in lines[-limit:]:
                    line = line.strip()
                    if line:
                        try:
                            events.append(json.loads(line))
                        except json.JSONDecodeError:
                            pass
        except Exception:
            pass
        return events

    @classmethod
    def get_funnel_summary(cls) -> FunnelSummary:
        """Aggregates local funnel metrics for Innovation Accounting."""
        events = cls.get_events(limit=5000)
        sessions = set()
        started = 0
        setup = 0
        aha = 0
        exported = 0

        for e in events:
            ev = e.get("event")
            sid = e.get("session_id")
            if sid:
                sessions.add(sid)
            if ev == "onboarding_started":
                started += 1
            elif ev == "setup_completed":
                setup += 1
            elif ev == "aha_moment_reached":
                aha += 1
            elif ev == "pdf_exported":
                exported += 1

        activation_rate = round((aha / started * 100.0) if started > 0 else 0.0, 1)
        export_rate = round((exported / started * 100.0) if started > 0 else 0.0, 1)

        return FunnelSummary(
            total_events=len(events),
            unique_sessions=len(sessions),
            onboarding_started_count=started,
            setup_completed_count=setup,
            aha_moment_reached_count=aha,
            pdf_exported_count=exported,
            activation_rate=activation_rate,
            export_completion_rate=export_rate
        )
