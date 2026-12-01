# Security Policy

CareerOS is committed to the security and privacy of our software products, user data, and the open-source community.

If you believe you have discovered a security vulnerability in CareerOS, please report it via private disclosure as outlined below. **Please do not report security vulnerabilities through public GitHub issues, discussions, or pull requests.**

---

## Supported Versions

Security updates are actively maintained and applied to the latest release on the `main` branch.

| Version | Supported          | Security Status |
| :--- | :---: | :--- |
| `2.4.x` (Latest) | :white_check_mark: | Actively supported with security patches and automated CI scanning. |
| `< 2.4.0` | :x: | End of life. Please upgrade to the latest release. |

---

## Reporting a Potential Security Vulnerability

To report a security vulnerability or sensitive defect:

1. **Email Disclosure**: Send a confidential report to `alaa.roucadi@gmail.com` with the subject tag `[SECURITY VULNERABILITY] CareerOS - <Vulnerability Type>`.
2. **GitHub Private Vulnerability Reporting**: Alternatively, if enabled on the repository, submit your report through the [GitHub Security Advisory Submission Form](https://github.com/aroucadi/career_os/security/advisories/new).

### Information to Include in Your Report
To help us triage and remediate the issue rapidly, please provide:
- **Product / Component**: Affected module (e.g., `api/`, `skills/ats-surgeon/`, `engine/`, `frontend/`).
- **Affected Version / Commit**: Git commit hash, release tag, or branch name.
- **Vulnerability Category**: E.g., remote code execution, prompt injection escape, credential leak, path traversal, denial of service, or PII leak.
- **Step-by-Step Reproduction**: Exact CLI commands, API payloads, or configuration required to trigger the issue.
- **Proof-of-Concept (PoC)**: Minimal reproducible script or test case.
- **Impact Assessment**: How an attacker could exploit this vulnerability and what data or system resources could be affected.

---

## Response & Coordinated Disclosure Timeline

- **Initial Acknowledgment**: Within 48 hours of receipt.
- **Triage & Assessment**: Within 5 business days, confirming vulnerability severity and scope.
- **Remediation & Patch**: Target resolution within 14 business days, depending on complexity.
- **Public Disclosure**: Coordinated release and disclosure advisory published simultaneously with the patch release. We will credit the security researcher who reported the issue (unless anonymity is requested).

---

## Automated Security Gates & Auditing

CareerOS maintains continuous security scanning across every pull request and release:
- **NVIDIA SkillEvaluator**: Tier 1 automated static security analysis and MCP least-privilege verification.
- **Bandit**: Python AST static security scanning (`bandit -r .`).
- **Gitleaks**: Automated secret and credential detection scanning for zero API key or token leakage.
- **SkillSpector**: Open agent skill supply-chain integrity, Unicode smuggling, and concealed executable scanning.

---

## Threat Model & Security Boundaries

1. **Local Privacy Invariance**: By default, CareerOS operates entirely on local hardware. When configured with local LLMs (Ollama or LM Studio), resume data, parsed candidate profiles, and audit transcripts are never transmitted over external networks.
2. **BYOK Secret Boundary**: Remote API keys (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, etc.) must reside exclusively in `.env` (which is strictly `.gitignore`'d). The server never exposes API keys via client-side endpoints or browser telemetry.
3. **Execution Sandbox**: Deterministic audit scripts in `skills/ats-surgeon/scripts/` run in standard user-space with zero external pip dependencies and no system-modifying capabilities.
