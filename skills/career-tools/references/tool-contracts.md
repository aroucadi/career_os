# CareerOS Tool Contracts & Action Specifications

This reference provides the interface contracts, command arguments, and payload schemas for CareerOS CLI commands and engine modules.

---

## 1. Unified CareerOS CLI Actions

All commands are invoked via `python careeros_cli.py <command> [options]`.

| Command | Key Arguments | Action Description | Primary Artifact Generated |
| :--- | :--- | :--- | :--- |
| `radar-scan` | `--query "<term>"`, `--location "<geo>"`, `--limit <int>`, `--profile <id>` | Scrapes and scores live requisitions from LinkedIn/web against candidate constraints. | Requisitions registered in `07_TARGET_JDS/` |
| `radar-fetch` | `--url "<job_url>"`, `--profile <id>` | Fetches and validates a single job posting URL with SSRF protection. | Standardized markdown mandate in `07_TARGET_JDS/` |
| `gap-report` | `--cv <path>`, `--profile <id>`, `--cache` | Executes multi-JD batch gap analysis across all mandates in `07_TARGET_JDS/`. | `cv_gap_report.html` and console breakdown |
| `heatmap` | `--out <path>` | Aggregates keyword frequencies across market mandates into a skill demand matrix. | `storage/market_heatmap.md` |
| `export-pdf` | `--version <str>` (e.g. `v12`) | Compiles resume HTML template into an A4 vector PDF via headless Chromium. | `resumes/export_<version>.pdf` |
| `enrich` | `--cv <path>`, `--profile <id>` | Scans CV for executive signals (scale, team headcount, budget, governance). | Terminal summary & structured signal table |

---

## 2. Dialectic Debate Runner (`engine.evaluators.debate.runner`)

Orchestrates a 3-agent adversarial debate on a candidate against a target mandate:

- **Prosecutor**: Identifies fatal dealbreakers, rate mismatches, commute traps, and unspoken red flags.
- **Advocate**: Identifies candidate strategic advantages, proof tokens, and positioning angles.
- **Arbiter**: Delivers final synthesized verdict (`GO`, `CONDITIONAL GO`, `NO-GO`), fit score (0–100), and positioning rationale.

### Payload Schema:
```json
{
  "jd_id": "JD_21_K2_Partnering_AI_Delivery",
  "verdict": "CONDITIONAL GO",
  "fit_score": 84.5,
  "trap_score": 15.0,
  "fatal_dealbreakers": [],
  "unspoken_red_flags": ["Requires heavy vendor RFP restructuring"],
  "positioning": "Lead AI Product Delivery Architect"
}
```

---

## 3. Pipeline CRM Stages (`engine.pipeline.repository`)

Career opportunities follow a strict deterministic lifecycle:

1. `DISCOVERED`: Requisition captured via radar scan or web URL ingestion.
2. `AUDITED`: Requisition evaluated via gap analysis and dialectic debate.
3. `TAILORED`: Resume and cover letter customized with Truth-Guarded bullet reframing.
4. `APPLIED`: Application dispatched to recruiter or hiring platform.
5. `SCREENING`: Initial recruiter telephone or asynchronous screening.
6. `INTERVIEWING`: Technical, hiring manager, or executive panel rounds.
7. `OFFER`: Formal compensation package under review or negotiation.
8. `REJECTED`: Application closed or declined (captures feedback and lessons).
