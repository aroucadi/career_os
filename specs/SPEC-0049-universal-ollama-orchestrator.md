# SPEC-0049: Universal Local LLM & Ollama Orchestrator Engine

- **Status**: DRAFT / PROPOSED
- **Type**: Core Engine & Model Orchestration
- **Author**: Principal Product Architect & Eng Lead
- **Target Release**: CareerOS 3.0.0
- **Tracking**: SPEC-0049 (Spec-Kit SDD Standard)

---

## 1. Executive Summary & Objective

To be truly self-hostable and privacy-first, CareerOS must support completely local execution without cloud API keys. SPEC-0049 specifies the resilient integration of **Ollama** as a first-class citizen alongside cloud providers (Gemini, Claude), with automatic model discovery and structured JSON extraction.

---

## 2. Requirements & Technical Architecture

### 2.1 Provider Discovery & Fallback Cascade
When evaluating an ATS gap or generating a tailored resume:
1. **Primary Check**: Check if `GEMINI_API_KEY` or `ANTHROPIC_API_KEY` exists.
2. **Local Fallback**: If no cloud keys exist, ping local Ollama (`http://localhost:11434` or `http://host.docker.internal:11434`).
3. **Model Auto-Detection**: Query `/api/tags` to detect installed models:
   - Prefer: `gemma3:4b`, `qwen3:4b`, `gemma3:12b`, `mistral:7b`.
4. **Mock Heuristic Safety Net**: If Ollama is not running and no keys exist, return deterministic heuristic scoring with a helpful UI banner: *"Running in heuristic demo mode. Connect Ollama or add an API key for live LLM reasoning."*

```mermaid
flowchart TD
    Req[Incoming Audit Request] --> CheckCloud{Cloud API Key Set?}
    CheckCloud -- Yes --> CloudCall[Gemini / Claude Provider]
    CheckCloud -- No --> CheckOllama{Ollama Reachable?}
    CheckOllama -- Yes --> OllamaCall[Local Ollama: Gemma 3 / Qwen 3]
    CheckOllama -- No --> HeuristicCall[Heuristic Rule Engine + Notice]
```

---

## 3. Verification & Acceptance Criteria
- [ ] CareerOS boots and processes gap audits when no environment variables are set.
- [ ] Correctly connects to host Ollama instance when running inside a Docker container.
- [ ] Gracefully falls back to heuristic engine with clear error/notice if Ollama is unreachable.
- [ ] Tests verify provider negotiation with 100% pass rate.
