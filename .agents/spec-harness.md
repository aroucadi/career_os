# Spec-Harness: Sovereign Executive AI Career Copilot & Agent Harness Engineering

**Repository**: CareerOS (`career_os`)  
**Specification Code**: `SPEC-HARNESS-001`  
**Standard**: Spec-Driven Development (SDD) & Open Agent Skills Standard  
**Lead Architect**: Lead Architect (`@careeros`)  
**Target Engine**: `engine/agents/careeros_harness.py` & `engine/storage/db.py`  
**Test Suite**: `tests/test_careeros_harness.py`  

---

## 1. Executive Strategic Positioning: April Dunford's "Obviously Awesome"

### 1.1 Market Positioning Strategy: Big Fish, Small Pond
Generic career software forces job seekers into a passive, undifferentiated pipeline:
- **Generic Trackers** (Teal, Huntr, Simplify): Passive Kanban boards and browser extensions that scrape applications without strategic vetting.
- **AI Keyword Stuffers** (Jobscan, generic ChatGPT prompts): Hallucinatory resume tailors that generate unverified AI clichés (`"results-driven visionary leader"`), triggering ATS spam filters and failing technical scrutiny.
- **Traditional Headhunters**: Opaque middlemen charging 20–30% placement fees while leaking candidate resumes without consent.

**CareerOS refuses to compete in the low-margin red ocean of generic job scrapers.** Instead, under April Dunford's **Big Fish, Small Pond** framework, CareerOS establishes and dominates a new subsegment:

> **Category**: Sovereign Executive AI Career Copilot  
> **Frame of Reference**: An autonomous, privacy-sovereign executive agent harness designed strictly for senior technologists, Staff/Principal Engineers, Fractional CTOs, and AI Delivery Leads earning €950–€1,500/day or $180k–$350k/year.

---

### 1.2 The 5+1 Core Components of CareerOS Positioning

| Component | Strategic Formulation | Empirical Grounding & Differentiation |
|:---|:---|:---|
| **1. True Competitive Alternatives** | Manual Excel trackers, generic ChatGPT wrappers, LinkedIn "Easy Apply" bots, high-fee recruitment brokers. | Senior leaders abandon generic tools because they cannot afford privacy leaks, junior role spam, or hallucinated CV bullets that fail background checks. |
| **2. Unique Technical Attributes** | 1. Autonomous ReAct Agent Harness with dynamic JSON schemas.<br>2. 3-Agent Dialectic Debate (Prosecutor vs. Advocate vs. Arbiter).<br>3. Deterministic PreToolUse Interlocks (Exit Code 2 on unsafe traversal).<br>4. Durable SQLite WAL Candidate Preference Memory.<br>5. OpenWorker Human-in-the-Loop Consequential Approval Gates (`ApprovalCard`).<br>6. Double Opt-In Cryptographic Consent Tokens. | Standard tools have static prompt strings and zero safety gates; CareerOS features an ACID-compliant multi-process harness with strict human agency. |
| **3. Value Themes** | **Sovereignty**: Complete candidate ownership; zero recruiter access without explicit cryptographic consent.<br>**Truth-Grounded Alignment**: ATS-verified STAR achievements with zero fabrication.<br>**Rate & Boundary Defense**: Strict enforcement of candidate day rate floors, remote policies, and dealbreakers. | Prevents executive burn-out, protects market reputation, guarantees candidates never negotiate against their own minimum floors. |
| **4. Target Market (Best-Fit ICP)** | Senior Tech Leaders, Staff/Principal Engineers, Fractional CTOs, Enterprise AI Delivery Managers, Head of Engineering. | High-earning, self-directed professionals with strict mobility constraints, high compensation floors, and zero tolerance for AI hallucinations. |
| **5. Market Category** | **Sovereign Executive AI Career Copilot** | Shifts customer mental context from "an app that tracks jobs I applied to" to "an autonomous executive staff officer managing my market leverage". |
| **+1. Relevant Trends** | 1. Exponential rise of Agentic AI & Autonomous Harnesses.<br>2. Proliferation of Fractional & Contractor Executive models.<br>3. Total failure of spam-based recruiting (ATS bots vs. candidate bots). | The collapse of inbound recruiter trust makes a sovereign, verified, double opt-in talent lake uniquely defensible. |

---

## 2. Agent Harness Engineering & OpenWorker SDK Primitives

Synthesizing Andrew Ng’s DeepLearning.AI *Agent Harness Engineering* curriculum and the OpenWorker SDK specification, CareerOS replaces fragile prompt-chaining with an industrial agent harness.

```mermaid
flowchart TD
    User([Executive Candidate]) -->|Goal / Mandate| Harness[CareerOS Agent Harness Loop]
    
    subgraph Harness [CareerOSHarness: ReAct Streaming Loop]
        direction TB
        Mem[Durable SQLite Preference Memory] -->|Inject Sovereignty Context| Plan[Dynamic Tool Decomposition]
        Plan --> Schemas[Dynamic JSON Schemas Discovery]
        Schemas --> Interlock{PreToolUse Interlock}
        Interlock -->|Traversal / Injection: Exit Code 2| Blocked[Halt & Return BLOCKED]
        Interlock -->|Allowed: Exit Code 0| Gate{Consequential Action?}
        Gate -->|Yes: tailor_resume_pdf / apply| Card[ApprovalCard: Human-in-the-Loop]
        Gate -->|No: radar_scan / dialectic_debate| Exec[Execute Registered Tool]
        Card -->|Approved| Exec
        Card -->|Rejected| Abort[Halt Consequential Execution]
        Exec --> Observe[Observe Tool Result]
        Observe --> Reflect[Update State & Ledger]
    end

    Reflect --> Stream([Vercel AI SDK Data Protocol: deltas / tool-calls / results])
    Stream --> User
```

### 2.1 Dynamic Tool Schemas vs. Keyword Matching
Rather than parsing free-form LLM outputs with regex or fuzzy string matching, the harness provides strict JSON Schema function declarations to the runtime (compatible with OpenAI, Gemini 3.8 Flash, and Claude tool protocols).

- `radar_scan`: Scrapes and scores live senior consulting and permanent mandates matching target criteria.
- `dialectic_debate`: Launches a 3-agent dialectic debate (Prosecutor vs Advocate vs Arbiter) on a target JD to expose hidden dealbreakers.
- `tailor_resume_pdf`: Synthesizes tailored STAR bullets, validates humanizer checks, and compiles headless A4 PDF.
- `pipeline_status`: Queries the active candidate CRM pipeline and stage progression.
- `query_market_memory`: Queries historical agency/client track records and rate precedents from episodic memory.
- `query_preference_memory`: Retrieves candidate's durable career preferences (rate floor, remote policy, dealbreakers) from SQLite memory.
- `update_preference_memory`: Persists updated career constraints or dealbreakers into the candidate's durable SQLite preference memory.

---

### 2.2 Durable Candidate Preference Memory (DeepLearning.AI Lesson 4)
Candidate preferences must not be ephemeral session variables lost on browser refresh. The harness anchors executive constraints directly in SQLite WAL storage via the `candidate_preferences` table.

#### SQLite WAL Schema
```sql
CREATE TABLE IF NOT EXISTS candidate_preferences (
    candidate_id TEXT PRIMARY KEY,
    career_mode TEXT NOT NULL DEFAULT 'freelance',
    min_day_rate REAL DEFAULT NULL,
    min_annual_salary REAL DEFAULT NULL,
    remote_policy TEXT NOT NULL DEFAULT '100% Remote',
    target_locations TEXT NOT NULL DEFAULT '["Europe", "Remote"]',
    dealbreakers TEXT NOT NULL DEFAULT '[]',
    preferred_tech TEXT NOT NULL DEFAULT '[]',
    raw_preferences_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_pref_mode ON candidate_preferences(career_mode);
```

#### Sovereign Boundary Injection Context
Before any LLM turn or tool planning, the harness queries `CandidatePreferenceMemory.get_prompt_context()`:
```
[SOVEREIGN CANDIDATE BOUNDARIES: Mode=freelance | Floor Rate=€1150.0/day | Remote Policy=100% Remote | Dealbreakers: unpaid overtime, on-site 5 days, crypto gambling]
```
Any mandate or recruiter action violating these boundaries is rejected before invoking costly compilation tools.

---

### 2.3 OpenWorker Human-in-the-Loop Approval Gates
Consequential actions (e.g. compiling PDFs, submitting applications, dispatching recruiter outreach) cannot be autonomously triggered without human oversight.

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Executive Candidate
    participant Harness as CareerOSHarness
    participant UI as Vercel AI SDK Client
    participant Tool as Consequential Tool (tailor_resume_pdf)

    Candidate->>Harness: "Tailor my resume for JD_30"
    Harness->>Harness: Detects Consequential Tool
    Harness->>UI: Emit ToolCall(id="appr_xxx", name="ApprovalCard", args={action, params, warning})
    UI->>Candidate: Renders Interactive Approval Card
    Candidate->>UI: Clicks "Approve" or "Reject"
    UI->>Harness: User Approval Decision ("APPROVED_BY_USER" / "REJECTED_BY_USER")
    alt Approved
        Harness->>UI: Emit ToolResult(id="appr_xxx", decision="APPROVED_BY_USER")
        Harness->>Tool: Execute tailor_resume_pdf(jd_id="JD_30")
        Tool-->>Harness: {status: "SUCCESS", pdf_url: "..."}
        Harness->>UI: Emit ToolResult + TextDelta
    else Rejected
        Harness->>UI: Emit ToolResult(id="appr_xxx", decision="REJECTED_BY_USER")
        Harness->>UI: Emit TextDelta("🛑 Action rejected by user. Consequential execution halted.")
    end
```

---

### 2.4 Deterministic PreToolUse Interlocks (Exit Code 2)
The harness guarantees defense-in-depth by running a deterministic gatekeeper prior to dispatching any tool:
1. **Path Traversal Interlock (`PATH-001`)**: Detects `..`, leading `/`, or `~` in file paths or identifiers; immediately halts execution with `exit_code: 2`.
2. **Injection Interlock (`INJ-001`)**: Scans parameters for SQL injection, subshell invocations, or python code execution (`drop table`, `--`, `rm -rf`, `exec(`); halts execution with `exit_code: 2`.

---

## 3. Verification & Test-Driven Development (TDD) Contract

All harness capabilities are strictly covered by automated regression tests in `tests/test_careeros_harness.py`:

```powershell
Set-Location "D:\rouca\DVM\workPlace\CareerOS"; py -m pytest tests/test_careeros_harness.py -v
```

### Test Suite Matrix
| Test Case | Scope | Expected Behavior |
|:---|:---|:---|
| `test_harness_tool_schemas` | Dynamic ReAct Tool Discovery | Verifies $\ge 7$ valid JSON Schema tool specifications. |
| `test_harness_guardrail_interlock_blocks_traversal` | Deterministic PreToolUse Gate | Blocks path traversal attempts with Exit Code 2 (`PATH-001`). |
| `test_harness_guardrail_interlock_blocks_injection` | PreToolUse Sanitization | Halts malicious SQL/shell injection with Exit Code 2 (`INJ-001`). |
| `test_candidate_preference_memory_sqlite_persistence` | Durable Preference Memory | Verifies ACID WAL storage, retrieval, and mutation in SQLite. |
| `test_harness_execute_preference_tool` | Tool Dispatch Layer | Verifies dynamic execution of preference query & update tools. |
| `test_harness_stream_approval_gate_approved` | OpenWorker Approval Card | Emits approval event and successfully executes consequential tool. |
| `test_harness_stream_approval_gate_rejected` | Consequential Circuit Breaker | Emits approval event and halts execution upon user rejection. |

---

## 4. Production Architectural Compliance
- **Zero-Dependency Core**: Uses Python built-in `sqlite3` configured with `PRAGMA journal_mode = WAL` and `PRAGMA synchronous = NORMAL`.
- **Streaming Compatibility**: 100% compliant with Vercel AI SDK data streaming protocol (`0:"text"`, `9:tool_call`, `a:tool_result`, `d:finish_message`).
- **Token Ledger Integration**: Real-time consumption tracking through `TokenLedgerManager`.
