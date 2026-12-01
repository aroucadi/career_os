# Open Agent Skill Specification: ATS-SURGEON

**Repository**: CareerOS (`career_os`)  
**Flagship Skill**: `skills/ats-surgeon`  
**License**: MIT  
**Standard**: Open Agent Skills Standard (`SKILL.md`)  
**Harnesses**: Google Antigravity, Claude Code, Gemini CLI, Cursor, Windsurf

---

## 1. Developer Bottleneck Addressed
Coding agents routinely generate generic, buzzword-laden resumes that get rejected by Applicant Tracking Systems (ATS) due to keyword mismatches, or worse, hallucinate ungrounded achievements that fail background checks. `ats-surgeon` enforces deterministic keyword extraction, calculated fit scoring, and Truth-Guarded bullet point diffs grounded in verified candidate facts.

## 2. Before vs. After Target
- **Before**: Candidate pastes a resume and JD into a chat prompt; agent outputs an unformatted text block filled with clichés (`spearheaded`, `dynamic results-driven leader`) and fabricated metrics.
- **After**: Agent activates `ats-surgeon`, runs `audit_resume.py` to isolate exact missing technical keywords, calculates a 0–100% score, applies factual bullet diffs, and compiles a pixel-perfect, ATS-parseable A4 PDF.

## 3. Supported Harnesses & Install Paths
- **Google Antigravity**: `~/.gemini/config/skills/ats-surgeon`
- **Claude Code**: `~/.claude/skills/ats-surgeon`
- **Gemini CLI**: `~/.gemini/skills/ats-surgeon`
- **Cursor**: `.cursor/skills/ats-surgeon`
- **Windsurf**: `.windsurf/skills/ats-surgeon`
