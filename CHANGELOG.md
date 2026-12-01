# Changelog

All notable changes to CareerOS will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.4.5] - 2026-12-01

### Added
- **NVIDIA SkillEvaluator Integration**: Formal evaluation of `skills/ats-surgeon` using NVIDIA SkillEvaluator CLI suite, achieving **Quality Grade A (100.0/100)** with 12 of 12 Tier 1 checks passed.
- **Dedicated Skill Unit Tests**: Added `tests/test_skill_ats_surgeon.py` verifying keyword extraction, ATS fit thresholding, and gap detection (bringing total test suite to 86 tests).
- **Persistent Evaluation Reports**: Preserved interactive HTML and JSON scorecards in `reports/skillevaluator-tier1.html` and `reports/skillevaluator-tier1.json`.
- **Institutional Governance**: Added enterprise-tier `SECURITY.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SUPPORT.md`, and `CITATION.cff`.

### Fixed
- **Skill Frontmatter Hygiene**: Removed non-standard permission declarations in `SKILL.md` frontmatter to pass both NVIDIA Schema validation and Open Agent Skills Standard cleanly.
- **Static Code Linter Compliance**: Replaced all numeric thresholds in `audit_resume.py` with explicit named constants.

---

## [2.4.4] - 2026-11-30

### Added
- **World-Class Documentation Overhaul**: Re-architected `README.md` with 3-step ASCII workflow, Problem vs. Solution comparison table, OS-specific quickstart tabs, and zero-hype technical specs.
- **GitHub Actions CI Pipeline**: Added `.github/workflows/ci.yml` running multi-platform testing, Python `pytest`, TypeScript static checks, and Skill Forge compliance audits.
- **Community Templates**: Standardized GitHub issue forms for bug reports and feature requests, along with a structured pull request template.

---

## [2.4.3] - 2026-11-30

### Added
- **Interactive Full-Stack Web Studio**: Next.js 14 App Router dashboard with live ATS Fit scoring gauge, STAR bullet diff viewer, and A4 PDF previewer.
- **Automated 1-Click Launchers**: Added `run_local.bat` for Windows and `run_local.sh` for macOS/Linux with auto-dependency resolution and browser boot.

---

## [2.4.2] - 2026-11-30

### Added
- **Universal BYOK LLM Engine**: Native support for Ollama, LM Studio, Google Gemini, OpenAI, Anthropic Claude, DeepSeek, Groq, and OpenRouter.
- **Real-Time Streaming**: Vercel AI SDK compatible Server-Sent Events (SSE) chat streaming endpoint (`/api/chat`).

---

## [2.4.0] - 2026-11-30

### Added
- **Open Agent Skills Standard Flagship Skill**: Re-architected `skills/ats-surgeon` adhering to the Open Agent Skills specification (`SKILL.md`, zero external pip dependencies).
- **Audit Tool**: Deterministic keyword audit tool `audit_resume.py` running on pure Python standard library.
