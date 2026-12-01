"""
CareerOS Telemetry API Router
==============================
Exposes endpoints for logging client funnel events and retrieving
anonymized conversion summaries for Innovation Accounting.
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from engine.telemetry.tracker import (
    TelemetryTracker,
    TelemetryEvent,
    FunnelSummary,
    VALID_FUNNEL_EVENTS
)

router = APIRouter(prefix="/api/telemetry", tags=["Funnel Telemetry & Observability"])


@router.post("/event", response_model=Dict[str, Any])
async def record_telemetry_event(payload: TelemetryEvent):
    """
    Records an activation funnel event (e.g. onboarding_started, setup_completed,
    aha_moment_reached, pdf_exported). Sanitizes and persists atomically to local ledger.
    """
    if payload.event not in VALID_FUNNEL_EVENTS:
        # Permit custom events but prefix with custom_
        payload.event = f"custom_{payload.event}"

    record = TelemetryTracker.log_event(payload)
    return {"status": "recorded", "event": record["event"], "timestamp": record["timestamp"]}


@router.get("/summary", response_model=FunnelSummary)
async def get_funnel_summary():
    """
    Retrieves the aggregated conversion funnel metrics (Activation Rate,
    Export Completion Rate, unique anonymous sessions).
    """
    return TelemetryTracker.get_funnel_summary()


@router.get("/recent", response_model=List[Dict[str, Any]])
async def get_recent_events(limit: int = 50):
    """Retrieves the most recent anonymized telemetry event records."""
    return TelemetryTracker.get_events(limit=limit)
