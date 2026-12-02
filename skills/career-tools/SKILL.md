---
name: career-tools
description: Execution toolchain for CareerOS. Use when executing CLI commands, scanning job feeds with radar, ingesting web JDs with SSRF validation, tailoring resumes, or extracting executive signals.
metadata:
  author: CareerOS Team <team@careeros.internal>
  version: "1.0.0"
  allowed-tools:
    - file_read
    - run_script
    - bash
  tags:
    - career-tools
    - cli
    - job-radar
    - resume-tailor
    - ats-parsing
---

# CAREER-TOOLS — CareerOS Action Execution & CLI Toolchain

## Purpose
CAREER-TOOLS provides the operational interface between autonomous agents and the CareerOS core engines. It orchestrates automated job discovery, SSRF-validated web requisition ingestion, batch ATS gap analysis, Truth-Guarded resume tailoring, executive signal enrichment, and headless A4 PDF compilation.

---

## Operating Principles & Positive Standards

1. **Deterministic Action Execution**: Always execute CLI commands and engine modules through verified entry points (`careeros_cli.py`, `career_radar`, `engine.url_ingest`).
2. **Positive Framing Over Raw Negative Constraints**:
   - Instead of fetching untrusted URLs directly, always pass web requisitions through SSRF-validated ingesters to verify safety against private subnets and cloud metadata IPs.
   - Instead of inventing unverified qualifications during resume tailoring, always reframe verified accomplishments with target vocabulary or surface unaddressed skills as developmental gaps.
   - Instead of generating unselectable raster PDFs, always compile vectorized A4 PDFs via headless Chromium to preserve ATS machine readability.
3. **Traceable Pipeline Progression**: Always update opportunity lifecycle stages in the pipeline repository (`engine.pipeline.repository`) as applications advance from discovery to submission.

---

## Prerequisites
- **Python Runtime**: Python 3.9+ with standard library and workspace dependencies.
- **Headless Browser (Optional)**: Chromium or Edge for A4 PDF compilation.
- **Network Access**: Outbound HTTPS connection for job board scraping (LinkedIn, Free-Work).

---

## Available Scripts

| Script | Command / Tool Call | Description | Exit Codes |
| :--- | :--- | :--- | :--- |
| `job_tools_cli.py` | `python skills/career-tools/scripts/job_tools_cli.py --jd <path> --format table` | Parses, inspects, and validates requisition structure, remote policy, comp, and skills. | `0`: Pass (Complete JD),<br>`1`: Findings (Missing fields),<br>`2`: File/CLI error |

*Agents can execute this tool via `run_script` or shell invocation:*
```bash
python skills/career-tools/scripts/job_tools_cli.py --text "# Senior Cloud Architect\nCompany: Acme Tech\nLocation: Paris (Remote Flexible)\nRate: EUR 850/day\nSkills: AWS, Kubernetes, Terraform." --format table
```

---

## Instructions & Execution Workflow (4 Phases)

### Phase 1: Opportunity Discovery & Radar Scanning
1. **Initiate Radar Scan**:
   - Scrape live job boards using `career_radar` to identify target opportunities:
     ```bash
     python careeros_cli.py radar-scan --query "AI Delivery Manager" --location "Europe" --limit 5
     ```
   - Alternatively, inspect individual captured requisitions using `scripts/job_tools_cli.py` via `run_script`.
2. **Dialectic Debate Arbitration**:
   - Run adversarial evaluation on high-match mandates via `engine.evaluators.debate.runner` to detect dealbreakers, compensation mismatches, or commute traps before proceeding.

### Phase 2: Web Requisition Ingestion & SSRF Safety
1. **Ingest Web Job Postings**:
   - Fetch and format remote job URLs using the safe ingestion engine:
     ```bash
     python careeros_cli.py radar-fetch --url "https://jobs.example.com/posting/12345"
     ```
2. **SSRF Guardrail Check**:
   - Confirm hostname resolves to public IP space; requests targeting cloud link-local metadata endpoints or private RFC 1918 subnets are rejected by `engine.url_ingest.URLJobIngestionEngine`.
   - Persist sanitized markdown mandates in `07_TARGET_JDS/`.

### Phase 3: Resume Tailoring & Executive Signal Enrichment
1. **Batch Gap Remediation**:
   - Compare candidate baseline resume against captured mandates:
     ```bash
     python careeros_cli.py gap-report --cv resumes/current_resume.md --cache
     ```
2. **Executive Signal Enrichment**:
   - Extract leadership and scale telemetry (budget ownership, squad counts, latency reductions):
     ```bash
     python careeros_cli.py enrich --cv resumes/current_resume.md
     ```
3. **Synthesize Truth-Guarded Bullets**:
   - Reframe candidate bullet points using `engine.compiler.tailor.ResumeTailor`, ensuring every newly introduced verb aligns with candidate facts.

### Phase 4: A4 PDF Compilation & Pipeline Progression
1. **Compile Vector PDF**:
   - Render the tailored resume into an ATS-compliant PDF:
     ```bash
     python careeros_cli.py export-pdf --version v12
     ```
2. **Update Opportunity State**:
   - Advance the opportunity record in `engine.pipeline.repository` to `TAILORED` or `APPLIED`.
   - Log token expenditures and operational metrics through `engine.billing.token_ledger`.

---

## Examples

### Example 1: Radar Scan & Requisition Inspection
```bash
python careeros_cli.py radar-scan --query "Cloud Architect" --limit 3
python skills/career-tools/scripts/job_tools_cli.py --jd 07_TARGET_JDS/JD_21.md --format table
```
*Expected Inspection Output:*
```text
=================================================================
Requisition: Senior Cloud Architect
Company:     Acme Systems
Location:    Remote Europe (Full Remote)
Comp / Rate: EUR 800/day
Skills (4):  aws, kubernetes, terraform, python
Status:      PASS (Structured JD)
=================================================================
```

### Example 2: Market Heatmap Synthesis
```bash
python careeros_cli.py heatmap --out storage/market_demand.md
```
*Action*: Aggregates recurring technical requirements across all target JDs into a ranked demand matrix.

---

## Limitations
- **Job Board Anti-Scraping**: Public scrapers may encounter CAPTCHA challenges during high-frequency requests; use polite rate limits (`time.sleep(1.0)`) or manual markdown pasting.
- **Chromium Environment**: Headless PDF compilation requires a local browser installation; text-based markdown outputs remain available in headless container environments.

---

## Troubleshooting

| Error / Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| `SSRF Protection Error` | Ingest URL points to internal IP or cloud metadata service | Verify target URL points to a public job board hostname. |
| `Requisition missing skills` | Unstructured JD text lacks common technical keywords | Update JD markdown with explicit requirements section or add custom tags. |
| `PDF compilation failed` | Chromium or Edge executable not detected in PATH | Install browser binary or review markdown output directly in `resumes/`. |
| `Candidate profile not found` | Invalid profile slug passed to CLI | Confirm profile JSON exists under `profiles/` or pass `--profile guest`. |
