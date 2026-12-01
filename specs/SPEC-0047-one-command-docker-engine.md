# SPEC-0047: One-Command Self-Hosted Docker Engine & Zero-Config Local Packaging

- **Status**: DRAFT / PROPOSED
- **Type**: Infrastructure & Developer Experience
- **Author**: Principal Product Architect & gStack Engineering Lead
- **Target Release**: CareerOS 3.0.0
- **Tracking**: SPEC-0047 (Spec-Kit SDD Standard)

---

## 1. Executive Summary & Objective

To replicate the organic viral adoption of top GitHub projects like **openGym** (11K+ stars), the barrier to entry must be reduced to **zero**. Developers must be able to run CareerOS locally within **60 seconds** using a single command:

```bash
docker compose up -d
```

Without needing to register API keys, install Node.js, configure Python virtual environments, or set up external databases.

---

## 2. Requirements & Technical Architecture

### 2.1 Functional Requirements
- **FR-1 (Single-Command Launch)**: A root `docker-compose.yml` that boots the unified container (Next.js frontend + FastAPI backend + SQLite database) on `http://localhost:8080`.
- **FR-2 (Offline / Zero-Key Fallback)**: If no `GEMINI_API_KEY` or `ANTHROPIC_API_KEY` is provided, CareerOS automatically connects to a local Ollama instance (`http://host.docker.internal:11434`) or falls back to an intelligent heuristic mock engine.
- **FR-3 (Persistent Storage)**: Volume mounts for `./storage`, `./profiles`, and `./resumes` to ensure zero data loss across container restarts.
- **FR-4 (Healthcheck & Fast Boot)**: Container must report healthy on `/api/health` within 15 seconds.

### 2.2 System Architecture

```mermaid
flowchart TD
    User([Developer / Candidate]) -->|Browses http://localhost:8080| C[Unified Container: careeros-app]
    subgraph Container[careeros-app:8080]
        N[Next.js Frontend: Standalone Node] <-->|Reverse Proxy / Internal HTTP| F[FastAPI Backend: Uvicorn]
        F <--> DB[(SQLite WAL: /app/storage/careeros.db)]
    end
    F -->|Optional Local LLM| O[Host Ollama: host.docker.internal:11434]
    F -->|Optional Cloud LLM| G[Gemini / Claude APIs via BYOK]
```

---

## 3. Verification & Acceptance Criteria

### Criteria Matrix:
- [ ] `docker compose up -d` starts cleanly on a machine without prior Python/Node installations.
- [ ] `GET http://localhost:8080/api/health` returns `{"status": "healthy"}` with `200 OK`.
- [ ] Uploading a resume and pasting a JD generates an ATS gap diagnosis without crashing if external keys are unset.
- [ ] All session data persists in `./storage/careeros.db` between `docker compose down` and `docker compose up`.
