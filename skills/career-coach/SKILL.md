---
name: career-coach
description: Executive career strategy, interview coaching, and diagnostic assessment. Use to formulate career pivot plans, prepare for STAR interviews, and evaluate candidate positioning.
metadata:
  author: CareerOS Team <team@careeros.internal>
  version: "1.0.0"
  allowed-tools:
    - file_read
    - run_script
  tags:
    - coaching
    - career-strategy
    - executive
    - interview-prep
    - star-method
---

# CAREER-COACH — Executive Career Strategy & Interview Coaching

## Purpose
CAREER-COACH elevates candidates into high-impact career opportunities through strategic positioning, multi-lens diagnostic evaluation, and behavioral interview simulation. It synthesizes perspectives across technical recruiting, hiring management, executive leadership, ATS engines, and labor market economics to produce outcome-driven career roadmaps.

---

## Operating Principles & Positive Standards

1. **Grounded Strategic Realism**: Always anchor recommendations in verified hiring mechanics and market realities rather than generic motivational platitudes.
2. **Positive Framing Over Raw Negative Constraints**:
   - Instead of issuing ungrounded criticism, always present identified skill gaps alongside concrete bridge projects and transferable equivalents.
   - Instead of using corporate buzzwords (e.g., "results-driven leader"), always supply quantified impact statements (e.g., "Led 4 cross-functional squads to reduce delivery cycle times by 35%").
   - Instead of fabricating experience to fill requirements, always document missing competencies as deliberate learning objectives or negotiate adjacent strengths.
3. **5-Pillar Structural Mandate**: Always format major strategic advice using the 5-Pillar structure: *Why It Matters*, *How It Improves Outcomes*, *Priority*, *Expected Impact*, and *Time Required*.

---

## Prerequisites
- **Python Runtime**: Python 3.9+ standard library (zero external pip packages required).
- **Candidate Context**: Baseline resume or work history summary, plus optional target requisition or career goal.

---

## Available Scripts

| Script | Command / Tool Call | Description | Exit Codes |
| :--- | :--- | :--- | :--- |
| `evaluate_coach_session.py` | `python scripts/evaluate_coach_session.py --file <path> --format table` | Evaluates coaching artifacts or STAR interview answers against rubrics and quantified metrics. | `0`: Pass ($\ge 80\%$),<br>`1`: Gaps detected ($< 80\%$),<br>`2`: File/CLI error |

*Agents can execute this evaluation directly via `run_script` or shell invocation:*
```bash
python scripts/evaluate_coach_session.py --text "Situation: Facing high latency. Task: Reduce p99 latency. Action: Architected Redis cache. Result: Cut latency by 45% and saved USD 120,000." --format table
```

---

## Instructions & Execution Workflow (4 Phases)

### Phase 1: Diagnostic Intake & Intent Dispatching
1. **Identify Candidate Seniority & Mode**:
   - **Quick Mode**: Tactical requests (single question review, bullet rewrite). Deliver immediate structured feedback within 1–2 screens.
   - **Strategy Mode**: Comprehensive career planning (career pivots, 30/60/90 outbound plans). Run structured diagnostic discovery.
   - **Executive Mode**: Director, VP, and C-Suite candidates. Focus on commercial outcomes, organizational transformation, and governance.
2. **Classify Intent**:
   - Map user inquiry to target workflow: Resume Review (`INT-01`), Strategic Tailoring (`INT-02`), Career Pivot (`INT-05`), Salary Benchmarking (`INT-11`), or Interview Preparation (`INT-12`).

### Phase 2: Multi-Lens Analytical Assessment
Synthesize candidate positioning across the 6 core evaluation perspectives detailed in `references/coaching-rubric.md`:
1. **Technical Recruiter Lens**: Evaluate 6-second visual skim, title progression, company tier, and keyword density.
2. **Hiring Manager Lens**: Assess technical architecture, problem-solving depth, and delivery track record.
3. **ATS Engine Lens**: Verify header hierarchy, standard section names, and keyword parseability.
4. **Executive Coach Lens**: Probe commercial scale, P&L responsibility, team leadership, and executive presence.
5. **Career Strategist Lens**: Calculate pivot feasibility, unique competitive wedge, and transferable skill bridges.
6. **Labor Market Analyst Lens**: Contextualize positioning against macro tech demand and AI disruption trends.

### Phase 3: Strategic Formulation & 5-Pillar Action Plan
Formulate strategic recommendations adhering strictly to the 5-Pillar schema:
- **Why It Matters**: Explain the market mechanism or hiring psychology driving the suggestion.
- **How It Improves Outcomes**: Define the direct effect on recruiter interest, ATS scoring, or interview callbacks.
- **Priority**: Assign Critical, High, Medium, or Low.
- **Expected Impact**: Project measurable improvements (e.g., +20% interview conversion, +15 ATS fit points).
- **Time Required**: Estimate realistic execution time (e.g., 30 minutes, 2 hours).

### Phase 4: STAR Interview Coaching & Iterative Simulation
When conducting interview preparation:
1. **Predict Questions**: Generate 5 behavioral questions, 5 technical deep dives, and 3 tough gap/weakness questions tailored to the target role.
2. **Structure Answers via STAR**:
   - **Situation (15%)**: Set the organizational context, team scale, and baseline challenge in 2 sentences.
   - **Task (15%)**: State the specific mandate and ownership boundary.
   - **Action (50%)**: Detail the exact technical decisions, tools, and cross-functional leadership deployed.
   - **Result (20%)**: Conclude with quantified metrics (currency saved, % efficiency, uptime, latency).
3. **Iterative Polish Loop**: Feed candidate draft answers into `scripts/evaluate_coach_session.py` via `run_script` to verify metric presence and eliminate passive clichés.

---

## Examples

### Example 1: 5-Pillar Strategic Recommendation
```markdown
### Recommendation: Pivot Lead Title to "Staff Cloud Platform Architect"
1. **WHY It Matters**: Recruiter search algorithms index standardized industry titles; internal company titles depress search visibility.
2. **HOW It Improves Outcomes**: Aligns directly with inbound recruiter boolean search queries for Staff-level platform roles.
3. **PRIORITY**: Critical.
4. **EXPECTED IMPACT**: +35% increase in weekly recruiter search appearances.
5. **TIME REQUIRED**: 10 minutes to update resume header and LinkedIn headline.
```

### Example 2: STAR Interview Story Refinement
- **Candidate Draft**: *"I managed the migration to cloud and our team finished ahead of schedule."*
- **Coached STAR Response**:
  - **Situation**: Our legacy on-premise payment gateway suffered 4 hours of monthly downtime during peak retail events.
  - **Task**: I was tasked with leading the zero-downtime migration of 12 microservices to AWS within a 6-month regulatory window.
  - **Action**: I architected an active-active blue/green deployment pipeline using Terraform and Kubernetes, while establishing automated rollback telemetry.
  - **Result**: Completed the migration 3 weeks early with 0 minutes of user-facing downtime, reducing infrastructure spend by USD 340,000 annually.

---

## Limitations
- **Live Voice Coaching**: This skill operates on written artifacts and simulated chat responses; live vocal tone and body language feedback require human coaching.
- **Regulatory Disclaimers**: Career compensation benchmarking provides market estimation, not binding legal or contract negotiation counsel.

---

## Troubleshooting

| Error / Issue | Root Cause | Solution |
| :--- | :--- | :--- |
| `Score < 80% on coaching script` | Missing quantified results or STAR components | Add explicit numbers (percentages, currency amounts, headcount) and verify all 4 STAR stages are articulated. |
| `Candidate hesitant on target role` | Unclear career direction | Activate Strategy Mode diagnostic to evaluate 3 adjacent market pathways before drafting materials. |
| `Candidate has employment gap` | Career hiatus or sabbatical | Reframe gap through continuous learning, open-source projects, or specialized advisory engagements. |
| `Recruiter skim fails in 6 seconds` | Summary overloaded with dense paragraphs | Restructure top 30% of resume with 3 bulleted executive highlights and a clear target headline. |

