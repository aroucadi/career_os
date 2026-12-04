"""
Test Suite for CareerOS Agent Harness (engine/agents/careeros_harness.py)
========================================================================
Verifies OpenWorker-style harness execution, dynamic ReAct schemas,
consequential approval gates, deterministic interlocks, and SQLite
durable candidate preference memory (DeepLearning.AI Lesson 4).
"""

import os
import tempfile
from pathlib import Path
import pytest
import asyncio
from engine.agents.careeros_harness import (
    CareerOSHarness,
    HarnessGuardrailInterlock,
    CandidatePreferenceMemory,
    CAREER_TOOL_SCHEMAS
)
from engine.billing.token_ledger import TokenLedgerManager

@pytest.fixture(autouse=True)
def ensure_credits():
    ledger = TokenLedgerManager.get_ledger("alex_rivera")
    ledger.balance_credits = 100

def test_harness_tool_schemas():
    harness = CareerOSHarness()
    schemas = harness.get_tool_definitions()
    assert len(schemas) >= 7
    names = {s["function"]["name"] for s in schemas}
    assert "radar_scan" in names
    assert "dialectic_debate" in names
    assert "tailor_resume_pdf" in names
    assert "pipeline_status" in names
    assert "query_market_memory" in names
    assert "query_preference_memory" in names
    assert "update_preference_memory" in names

    for s in schemas:
        assert s["type"] == "function"
        fn = s["function"]
        assert "name" in fn
        assert "description" in fn
        assert "parameters" in fn
        assert fn["parameters"]["type"] == "object"

def test_harness_guardrail_interlock_blocks_traversal():
    # Attempt path traversal in JD argument
    res = HarnessGuardrailInterlock.inspect("dialectic_debate", {"jd_id": "../../etc/passwd"})
    assert res["allowed"] is False
    assert res["exit_code"] == 2
    assert res["rule"] == "PATH-001"

    # Benign JD argument
    clean_res = HarnessGuardrailInterlock.inspect("dialectic_debate", {"jd_id": "JD_30"})
    assert clean_res["allowed"] is True
    assert clean_res["exit_code"] == 0

def test_harness_guardrail_interlock_blocks_injection():
    # Attempt SQL injection syntax
    res = HarnessGuardrailInterlock.inspect("query_preference_memory", {"candidate_id": "alex'; DROP TABLE candidate_preferences;--"})
    assert res["allowed"] is False
    assert res["exit_code"] == 2
    assert res["rule"] == "INJ-001"

def test_candidate_preference_memory_sqlite_persistence():
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
        temp_db_path = Path(tmp.name)

    try:
        # 1. Fetch defaults for candidate
        prefs = CandidatePreferenceMemory.get_preferences("alex_rivera", db_path=temp_db_path)
        assert prefs["candidate_id"] == "alex_rivera"
        assert prefs["career_mode"] in ["freelance", "permanent"]
        assert prefs["min_day_rate"] >= 800.0
        assert "dealbreakers" in prefs

        # 2. Update preferences
        updated = CandidatePreferenceMemory.update_preferences(
            "alex_rivera",
            {"min_day_rate": 1150.0, "dealbreakers": ["unpaid overtime", "on-site 5 days", "crypto gambling"]},
            db_path=temp_db_path
        )
        assert updated["min_day_rate"] == 1150.0
        assert "crypto gambling" in updated["dealbreakers"]

        # 3. Re-read from a fresh query to verify SQLite durability
        refetched = CandidatePreferenceMemory.get_preferences("alex_rivera", db_path=temp_db_path)
        assert refetched["min_day_rate"] == 1150.0
        assert "crypto gambling" in refetched["dealbreakers"]

        # 4. Prompt context formatting
        ctx = CandidatePreferenceMemory.get_prompt_context("alex_rivera", db_path=temp_db_path)
        assert "SOVEREIGN CANDIDATE BOUNDARIES" in ctx
        assert "1150.0" in ctx
    finally:
        if temp_db_path.exists():
            try:
                os.remove(temp_db_path)
            except Exception:
                pass

def test_harness_execute_preference_tool():
    harness = CareerOSHarness(profile_id="alex_rivera")
    # Query tool
    res = harness.execute_tool("query_preference_memory", {"candidate_id": "alex_rivera"})
    assert res["candidate_id"] == "alex_rivera"
    assert "min_day_rate" in res

    # Update tool
    up_res = harness.execute_tool("update_preference_memory", {
        "candidate_id": "alex_rivera",
        "preferences": {"remote_policy": "Strictly 100% Remote"}
    })
    assert up_res["remote_policy"] == "Strictly 100% Remote"

@pytest.mark.asyncio
async def test_harness_stream_approval_gate_approved():
    harness = CareerOSHarness(profile_id="alex_rivera")
    chunks = []

    # Tailor triggers consequential approval card
    async for chunk in harness.execute_harness_stream(
        "Tailor my resume for JD_30",
        require_approvals=True,
        user_approval_decision="APPROVED_BY_USER"
    ):
        chunks.append(chunk)

    full_output = "".join(chunks)
    assert "CareerOS Agent Harness Initialized" in full_output
    assert "Durable Preference Memory Loaded" in full_output
    assert "ApprovalCard" in full_output
    assert any("9:{" in c for c in chunks) # Tool Call
    assert any("a:{" in c for c in chunks) # Tool Result
    assert any("d:{" in c for c in chunks) # Finish Message

@pytest.mark.asyncio
async def test_harness_stream_approval_gate_rejected():
    harness = CareerOSHarness(profile_id="alex_rivera")
    chunks = []

    # Rejection should halt loop before consequential PDF compilation
    async for chunk in harness.execute_harness_stream(
        "Tailor my resume for JD_30",
        require_approvals=True,
        user_approval_decision="REJECTED_BY_USER"
    ):
        chunks.append(chunk)

    full_output = "".join(chunks)
    assert "ApprovalCard" in full_output
    assert "Human Approval Gate" in full_output
    assert "rejected by user" in full_output
    # Should not dispatch the consequential tool execution
    assert "Dispatching tool `tailor_resume_pdf`" not in full_output
