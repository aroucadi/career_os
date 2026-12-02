---
name: ats-surgeon
description: Use when evaluating a resume against a job description, calculating ATS fit score, diagnosing missing keyword gaps, generating Truth-Guarded bullet diffs, or compiling ATS-parseable A4 PDF resumes.
metadata:
  author: Alaa Eddine Roucadi <alaa.roucadi@gmail.com>
  version: "2.4.4"
  allowed-tools:
    - file_read
    - run_script
    - bash
  tags:
    - ats
    - resume
    - career
    - audit
    - tailoring
---

# ATS-SURGEON — Forensic ATS Audit & Surgical Tailoring

## Purpose
ATS-SURGEON transforms generic resumes into forensic, keyword-aligned, ATS-compliant career profiles without fabricating claims or hallucinating metrics. It guarantees candidate applications pass automated screening filters while preserving complete ground truth against verified experience.

---

## Operating Axiom: Zero Hallucination (Truth-Guarded Invariance)
Never invent unverified metrics, past employers, or certifications. Every bullet reframing must be grounded in verified candidate evidence. If a target requirement cannot be substantiated by the candidate's history, flag it as an **Addressable Gap** rather than fabricating experience.

---

## Prerequisites
- **Python**: 3.9+ (Zero third-party pip dependencies; uses standard library `argparse`, `re`, `json`, `sys`).
- **PDF Compilation (Optional)**: Headless Chromium / Chrome for compiling pixel-perfect A4 PDF templates.

---

## Available Scripts

| Script | Command / Tool Call | Description | Exit Codes |
| :--- | :--- | :--- | :--- |
| `audit_resume.py` | `python scripts/audit_resume.py --resume <cv.md> --jd <jd.txt> --format table` | Evaluates keyword overlap, surfaces missing competencies, and scores ATS alignment (0–100%). | `0`: Pass ($\ge 80\%$),<br>`1`: Gaps detected ($< 80\%$),<br>`2`: File/CLI error |

*Agents can execute this tool via `run_script` or shell invocation:*
```bash
python scripts/audit_resume.py --resume resumes/current_resume.md --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md --format table
```

---

## Instructions & Execution Workflow (4 Phases)

### Phase 1: Ingestion & Baseline Parsing
1. **Intake Artifacts**:
   - Master Resume (`resume.md` or raw text).
   - Target Job Description (`jd.md` or URL).
2. **Deterministic Extraction**:
   - Extract core skills, methodologies, tooling, and governance keywords from the JD.
   - Execute the deterministic audit script:
     ```bash
     python scripts/audit_resume.py --resume <path_to_resume> --jd <path_to_jd> --format table
     ```

### Phase 2: Forensic Gap Scoring
Evaluate the alignment across four weighted categories (0–100% composite score):
1. **Core Technical Competencies (35%)**: Direct matches on required frameworks, languages, and architectures.
2. **Domain & Industry Experience (25%)**: Contextual evidence (e.g., Telecom, Banking, HealthTech, B2B SaaS).
3. **Leadership & Operating Scale (25%)**: Team size, squad topologies, budget ownership, and telemetry.
4. **Certifications & Governance (15%)**: Compliance (SAFe, PMP, AWS, EU AI Act, OWASP).

Identify **Fatal Gaps**: Skills explicitly required in the JD that are absent from the resume.

### Phase 3: Surgical Truth-Guarded Diff
Generate side-by-side bullet diffs adhering to the STAR method:
- **Before**: Candidate's existing bullet point.
- **After**: Reframed bullet highlighting target domain terminology and verified metrics.
- **Grounding Source**: Explicit reference to verified candidate facts.

### Phase 4: ATS-Compliant A4 Compilation
Compile the updated markdown into standard A4 PDF format via headless Chromium:
```bash
python -m engine.compiler.pdf_compiler --html <path_to_html> --output <path_to_pdf>
```

Verify the generated PDF:
- Single/two-page strictly constrained.
- Clean standard typography (`Inter`, `Helvetica`, `Calibri`).
- Zero multi-column table layouts that break ATS text scrapers.

---

## Examples

### Example 1: CLI Forensic Keyword Audit
```bash
python scripts/audit_resume.py --resume resumes/candidate.md --jd 07_TARGET_JDS/JD_30.md --format table
```
*Expected Output:*
```text
======================================================================
ATS Fit Score : 44% [FAIL < 80%] (Keyword Overlap: 40.6%)
Matched Terms : 26 / 64 competencies verified
Missing Gaps  : ai-dlc, agentic-sdlc, safe-agile, okrs, value-stream
======================================================================
```

### Example 2: Truth-Guarded Bullet Reframing
```diff
- [Before] Worked on CI/CD pipelines and deployment automation for the banking platform.
+ [After]  Architected zero-downtime CI/CD pipelines on AWS/Kubernetes for 4 banking services, cutting release cycles from 14 days to 4 hours with 99.99% deployment reliability.
```

---

## Error Handling & Validation
- **Exit Code 0**: Strong alignment ($\ge 80\%$). The resume is ready for recruiter submission.
- **Exit Code 1**: Critical competency gaps detected ($< 80\%$). The agent must trigger Phase 3 to reframe verified experience or document addressable gaps.
- **Exit Code 2**: File not found or invalid CLI arguments. Check input paths.

---

## Limitations
- **Lexical Stemming**: The static audit tool uses exact keyword stemming; nuanced semantic equivalences outside common synonyms require LLM or candidate review.
- **Chromium Dependency**: Compiling high-fidelity PDFs requires local Chromium installation; pure text and markdown modes require no browser.

---

## Troubleshooting

| Issue / Error | Root Cause | Solution |
| :--- | :--- | :--- |
| `Error: Resume file not found` | Invalid relative path passed to `--resume` | Verify the file path exists using `ls` or `dir` before invoking. |
| `ATS Fit Score < 50%` | Resume lacks target domain keywords | Check missing gaps list and reframe verified past projects containing those tools. |
| `PDF text unselectable in ATS` | PDF generated as flattened image | Use `engine.compiler.pdf_compiler` to ensure vector text layer is preserved. |
