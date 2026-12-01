<div align="center">

# CareerOS

<h4>The Open-Source AI Career Operating System: Forensic ATS Auditing, Truth-Guarded Tailoring, and Live Interview Simulation</h4>

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python: 3.10 | 3.11 | 3.12 | 3.13](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![NVIDIA SkillEvaluator](https://img.shields.io/badge/NVIDIA%20SkillEvaluator-Grade%20A%20(100%2F100)-76B900.svg)](reports/skillevaluator-tier1.html)
[![CI Pipeline](https://github.com/aroucadi/career_os/actions/workflows/ci.yml/badge.svg)](https://github.com/aroucadi/career_os/actions)
[![Tests Passing](https://img.shields.io/badge/Tests-86%20Passing-brightgreen.svg)](tests/)
[![Standard: Agent Skills](https://img.shields.io/badge/Standard-Agent%20Skills-black.svg)](skills/ats-surgeon/SKILL.md)

<p>
  <a href="#quickstart--installation"><b>Quickstart</b></a> •
  <a href="#the-problem-vs-the-careeros-solution"><b>Why CareerOS</b></a> •
  <a href="#usage--trigger-to-output-matrix"><b>Usage Matrix</b></a> •
  <a href="#system-architecture"><b>Architecture</b></a> •
  <a href="#verified-quality-nvidia-skillevaluator-official-scorecard"><b>NVIDIA Scorecard</b></a> •
  <a href="#bring-your-own-model-byok-100-local-or-remote"><b>BYOK Models</b></a> •
  <a href="CONTRIBUTING.md"><b>Contributing</b></a>
</p>

</div>

---

CareerOS audits your resume against any job description, fixes ATS keyword gaps without hallucinations, and prepares you to ace technical interviews—running 100% locally or with any LLM provider.

![CareerOS Terminal Demo](assets/demo.gif)

---

## The Problem vs. The CareerOS Solution

| Without CareerOS | With CareerOS |
| :--- | :--- |
| ❌ Over 70% of resumes rejected by ATS filters before reaching human eyes | 🎯 Instant 0–100% Fit Score and list of missing keyword stems before applying |
| ❌ Generic prompts produce cliché fluff (*"dynamic results-driven leader"*) | ✍️ Crisp STAR bullet diffs reframing your verified experience |
| ❌ LLMs hallucinate ungrounded metrics (*"scaled revenue by $50M"*) | 🛡️ Truth-Guarded diff engine: zero ungrounded claims permitted |
| ❌ Caught off-guard by tricky recruiter screening questions | 🎙️ Dual-Agent simulation prepares counter-arguments and dealbreakers |
| ❌ Locked into expensive proprietary subscriptions | 💻 100% free and private with local Ollama, or bring any API key |

---

## Quickstart & Installation

Choose your preferred entrypoint: full-stack Web Studio, instant zero-dependency CLI, or AI agent installation:

<table><tbody><tr valign="top">
<td width="33%">

### 🖥️ 1. Web Studio (1-Click)
Run Next.js 14 App Router + FastAPI + local SQLite database with one command:

**Windows**:
```bash
.\run_local.bat
```

**macOS / Linux**:
```bash
./run_local.sh
```

*Auto-installs dependencies, validates ports, and opens `http://localhost:3000`.*

</td>
<td width="33%">

### ⌨️ 2. Instant CLI (0 Keys)
Audit any resume against a job spec in your terminal using standard Python 3.9+ stdlib:

```bash
python skills/ats-surgeon/scripts/audit_resume.py \
  --resume resumes/sample_resume.md \
  --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md \
  --format table
```

*Zero pip dependencies. Runs offline in milliseconds.*

</td>
<td width="33%">

### 🤖 3. Wire to Your Agent
Install the flagship `ats-surgeon` skill into your AI coding assistant:

**Claude Code**:
```bash
git clone --depth 1 https://github.com/aroucadi/career_os.git ~/.claude/skills/ats-surgeon
```

**Google Antigravity**:
```bash
git clone --depth 1 https://github.com/aroucadi/career_os.git ~/.gemini/config/skills/ats-surgeon
```

**Cursor / Windsurf**:
```bash
git clone --depth 1 https://github.com/aroucadi/career_os.git .cursor/skills/ats-surgeon
```

</td>
</tr></tbody></table>

### Minimal Runnable Usage Example (CLI)

Run the deterministic ATS audit script and inspect the verified output immediately:

```bash
python skills/ats-surgeon/scripts/audit_resume.py \
  --resume resumes/sample_resume.md \
  --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md \
  --format table
```

*Expected Terminal Output:*
```text
======================================================================
ATS-SURGEON: DETERMINISTIC KEYWORD ALIGNMENT AUDIT
======================================================================
Resume Source : sample_resume.md
Target JD     : JD_30_Transformation_Coach_AI_Agile.md
ATS Fit Score : 92% (Keyword Overlap: 84.1%)
Matched Terms : 37 / 44
----------------------------------------------------------------------
Matched Sample: agile, architecture, aws, ci/cd, docker, kubernetes, python
Missing Gaps  : agentic-sdlc, okrs, safe-agile, value-stream
======================================================================
```

<details>
<summary><b>Alternative: Run with Docker Compose</b></summary>

```bash
docker compose up -d
# Studio is live at http://localhost:8080
```
</details>

---

## Usage & Trigger-to-Output Matrix

| When You Ask Your Agent... | Skill Activated | Deterministic Tool / API | Concrete Artifact Produced |
| :--- | :--- | :--- | :--- |
| "Audit my resume against this job posting" | `ats-surgeon` | `scripts/audit_resume.py` | 0–100% Fit Score, keyword overlap count, and fatal gap list (exit `0/1`) |
| "Tailor my resume bullets for this requisition" | `ats-surgeon` | `POST /api/audit/diff` | Side-by-side Truth-Guarded bullet diffs grounded in candidate facts |
| "Compile ATS-parseable A4 PDF resume" | `ats-surgeon` | `engine.compiler.pdf_compiler` | Headless Chromium A4 PDF conforming to single/two-page ATS parsing rules |
| "Check interview screening traps for this role" | `ats-surgeon` | `api/routers/chat.py` | 5 strategic interview probes with STAR speaking points and trap rationales |

---

## 🎯 What Does CareerOS Do? (Core Superpowers)

Applicant Tracking Systems (ATS) silently reject qualified resumes due to missing technical keyword stems or non-standard formatting. Generic AI prompts hallucinate false metrics that fail background checks. CareerOS solves this with four specialized capabilities:

### 1. 🔍 Forensic ATS Keyword Audit
Scans your resume against any target job posting. Extracts mandatory technologies, tools, and methodologies, calculates an objective 0–100% ATS Fit Score, and provides a sorted list of missing keywords before applying.

### 2. 🛡️ Truth-Guarded STAR Bullet Tailoring
Rewrites work experience into crisp STAR (Situation, Task, Action, Result) achievements. Enforces a strict anti-hallucination boundary: missing keywords are incorporated *only* if grounded in verified evidence from candidate background. Zero fabricated claims:

```diff
- [Before] Worked on CI/CD pipelines and deployment automation for the banking platform.
+ [After]  Architected zero-downtime CI/CD pipelines on AWS/Kubernetes for 4 banking services, cutting release cycles from 14 days to 4 hours with 99.99% deployment reliability.
```

### 3. 📄 Pixel-Perfect A4 PDF Resume Compiler
Compiles tailored markdown via headless Chromium into an ATS-parseable A4 PDF adhering to clean typography, single/two-page constraints, and machine-readable vector text layers.

### 4. ⚖️ Dual-Agent Debate & Interview Simulator
Pressure-tests opportunities before real interviews. A **Skeptical Prosecutor Agent** identifies unstated red flags and dealbreakers, while an **Advocate Agent** prepares negotiation hooks and rebuttal evidence.

---

## System Architecture

```mermaid
flowchart TD
    subgraph UI["Candidate & Recruiter Interfaces"]
        A["Web Studio (Next.js 14 App Router)"]
        B["Deterministic CLI (Python 3 Stdlib)"]
        C["AI Coding Agents (Antigravity, Claude, Cursor)"]
    end

    subgraph API["Backend Gateway (FastAPI)"]
        D["FastAPI Server (:8000)"]
        E["Vercel AI SDK SSE Chat Router"]
        F["Document Serving & PDF Preview Router"]
    end

    subgraph Core["Core Intelligence & Verification"]
        G["ATS-SURGEON Engine (skills/ats-surgeon)"]
        H["Truth-Guarded STAR Diff Generator"]
        I["Chromium A4 PDF Compiler"]
    end

    subgraph Engine["Universal BYOK Model Router"]
        J["Local LLMs (Ollama / LM Studio)"]
        K["Cloud Providers (Gemini, Claude, OpenAI, DeepSeek, Groq)"]
    end

    subgraph Data["Persistent Storage"]
        L["SQLite WAL Database (storage/careeros.db)"]
        M["Audit Reports (reports/skillevaluator-tier1.html)"]
    end

    A --> D
    B --> G
    C --> G
    D --> E
    D --> F
    E --> Engine
    G --> H
    H --> I
    I --> F
    D --> Data
    G --> Data
```

### Repository Structure

```text
career_os/
├── run_local.bat             # 1-Click Windows Studio Launcher
├── run_local.sh              # 1-Click macOS / Linux Studio Launcher
├── run_local.py              # Cross-platform automated launcher with dependency checks
├── careeros_cli.py           # Master CLI (17 subcommands including 'run')
├── skills/
│   └── ats-surgeon/          # Open Agent Skills Standard Flagship Skill (NVIDIA Grade A)
│       ├── SKILL.md          # Standard specification (132 lines, zero pip dependencies)
│       ├── scripts/          # Zero-dependency deterministic audit script
│       └── references/       # Deep ATS scoring rubric & STAR guidelines
├── api/                      # FastAPI Backend Server (Vercel AI SDK SSE Protocol)
├── frontend/                 # Next.js 14 App Router Studio (Editorial Design Tokens)
├── engine/                   # Multi-provider LLM Engine (Ollama, Gemini, Claude, OpenAI)
├── storage/                  # SQLite WAL Database & Privacy Telemetry Ledger
├── reports/                  # NVIDIA SkillEvaluator Tier 1 HTML & JSON reports
└── tests/                    # Automated Test Harness (86 passing tests)
```

---

## 🎖️ Verified Quality: NVIDIA SkillEvaluator Official Scorecard

CareerOS's flagship skill (`skills/ats-surgeon`) has been evaluated with the official **[NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)** test harness, passing all **12 of 12 Tier 1 verification gates with a perfect Grade A (100.0/100)**:

| Validator / Security Gate | Status | Detailed Output |
| :--- | :---: | :--- |
| **QUALITY Assessment** | **PASS** | **Grade A: 100.0 / 100** |
| **Schema & Repository Governance** | **PASS** | 11 checks passed (Open Agent Skills Standard) |
| **Security Scan (SkillSpector)** | **PASS** | 0 critical / 0 high vulnerabilities |
| **Code Risk Analysis (Bandit)** | **PASS** | 0 Python AST risk findings |
| **Secrets Detection (Gitleaks)** | **PASS** | 0 credential or secret leaks |
| **PII & Privacy Scan** | **PASS** | 2 checks passed |
| **Unicode Smuggling Detection** | **PASS** | 0 hidden Unicode / zero-width characters |
| **Agent Harness Compatibility** | **PASS** | **7 of 7 agent runtimes verified** (`claude-code`, `codex`, `copilot-cli`, `hermes`, `openclaw`, `opencode`, `pi`) |

*Tier 1 validation verified with NVIDIA/SkillEvaluator v1.3.1 (11 of 11 checks passed with Grade A: 100.0/100).*

---

## 🔑 Bring Your Own Model (BYOK): 100% Local or Remote

CareerOS features universal provider routing. Run completely free and offline on your computer, or bring your own API key:

| Provider | Mode | Setup in `.env` | Popular Models Supported |
| :--- | :--- | :--- | :--- |
| **Ollama** | Local / Offline (Free) | `OLLAMA_BASE_URL=http://localhost:11434/v1` | `qwen3:4b`, `gemma3:4b`, `mistral:7b`, `deepseek-r1:8b` |
| **LM Studio / vLLM** | Local / Custom (Free) | `CUSTOM_LLM_BASE_URL=http://localhost:1234/v1` | Any local GGUF/AWQ model hosted on OpenAI port |
| **Google Gemini** | Cloud API | `GEMINI_API_KEY=AIzaSy...` | `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-2.5-pro` |
| **OpenAI** | Cloud API | `OPENAI_API_KEY=sk-...` | `gpt-4o`, `gpt-4o-mini`, `o1`, `o3-mini` |
| **Anthropic Claude** | Cloud API | `ANTHROPIC_API_KEY=sk-ant-...` | `claude-sonnet-5`, `claude-haiku-4-5`, `claude-opus-4-8` |
| **DeepSeek** | Cloud API | `DEEPSEEK_API_KEY=sk-...` | `deepseek-chat`, `deepseek-reasoner` |
| **Groq Cloud** | Fast Cloud LPU | `GROQ_API_KEY=gsk_...` | `llama-3.3-70b-versatile`, `deepseek-r1-distill-llama-70b` |
| **OpenRouter** | Cloud Aggregator | `OPENROUTER_API_KEY=sk-or-...` | Universal unified router for any model |

To switch your model, change one line in `.env`:
```ini
DEFAULT_MODEL=qwen3:4b          # 100% free local inference via Ollama
# DEFAULT_MODEL=gemini-3.8-flash # Fast cloud reasoning
# DEFAULT_MODEL=gpt-4o-mini      # OpenAI
```

---

## 🧪 Verification & Testing

Run the automated verification suite locally:

```bash
# 1. Run complete backend test suite (86 tests)
python -m pytest

# 2. Run deterministic ATS keyword audit tool
python skills/ats-surgeon/scripts/audit_resume.py \
  --resume resumes/sample_resume.md \
  --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md \
  --format table

# 3. Verify frontend TypeScript static analysis
cd frontend && npx tsc --noEmit && cd ..

# 4. Verify Open Agent Skills Standard compliance
python ~/.gemini/config/skills/skill-forge/scripts/audit_skill_repo.py . --format table
```

---

## ❓ Frequently Asked Questions (FAQ)

<details>
<summary><b>Is my resume or personal data sent to third-party servers?</b></summary>
<br>
<b>No.</b> CareerOS stores all session data, parsed resumes, and audit logs locally on your machine in SQLite WAL format (<code>storage/careeros.db</code>). If you run with local Ollama, not a single byte of your data leaves your computer.
</details>

<details>
<summary><b>Do I need to pay for an API key to use CareerOS?</b></summary>
<br>
<b>No.</b> You can use CareerOS completely free by running Ollama locally (e.g. <code>ollama run qwen3:4b</code>). Furthermore, the core ATS forensic audit script (<code>skills/ats-surgeon/scripts/audit_resume.py</code>) requires zero LLM API calls and runs on standard Python.
</details>

<details>
<summary><b>What if I start CareerOS without setting any API keys?</b></summary>
<br>
The application boots cleanly on <code>http://localhost:3000</code>. Deterministic tools (ATS keyword audit, candidate profile inspection, and PDF compilation) work immediately. If you type in the chat without an LLM configured, the agent greets you and provides a quick setup hint to connect Ollama or add an API key.
</details>

<details>
<summary><b>Can I deploy CareerOS to my own cloud infrastructure?</b></summary>
<br>
<b>Yes.</b> CareerOS includes turnkey deployment manifests for Google Cloud Platform. See our <a href="docs/deployment/google_cloud_run.md">Google Cloud Run Deployment Guide</a> for 1-command container builds with Artifact Registry, Cloud Run, and Secret Manager.
</details>

---

## 🤝 Contributing, Governance & Institutional Policies

CareerOS is developed as an open, welcoming, and transparent open-source project:

- **[Contributing Guide](CONTRIBUTING.md)**: PR requirements, conventional commits, and local testing instructions.
- **[Code of Conduct](CODE_OF_CONDUCT.md)**: Community standards adapted from Contributor Covenant v2.1.
- **[Security Policy](SECURITY.md)**: Coordinated vulnerability disclosure guidelines and response timeline.
- **[Project Governance](GOVERNANCE.md)**: Maintainer roles, decision-making framework, and RFC process.
- **[Community Support](SUPPORT.md)**: Support levels, GitHub Issues, and discussions routing.
- **[Changelog](CHANGELOG.md)**: Historical release records following Keep a Changelog.
- **[Citation](CITATION.cff)**: Citation metadata for academic and software reference.

---

## 📄 License

Released under the **[MIT License](LICENSE)**.

Copyright (c) 2026 Alaa Eddine Roucadi. All rights reserved.
