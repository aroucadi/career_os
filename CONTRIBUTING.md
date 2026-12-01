# Contributing to CareerOS

Contributions are welcome from developers, prompt engineers, career architects, and AI researchers worldwide through GitHub pull requests.

CareerOS adheres to the **Open Agent Skills Standard** and enterprise-grade software engineering hygiene. This guide outlines our contribution standards, PR requirements, and local validation workflow.

---

## Before Opening a Pull Request

1. **Discuss Substantial Changes**: Open an issue or RFC discussion first before spending non-trivial implementation effort.
2. **Keep Secrets & PII Out**: Never commit `.env` files, credentials, private API keys, or unredacted personal information.
3. **Write Focused Tests**: Add unit and integration tests for every new business logic block, data schema change, or CLI tool.
4. **Run Verification Locally**: Ensure the full test suite (`pytest`), TypeScript compilation (`tsc --noEmit`), and Skill Evaluator static checks pass before submitting.
5. **Update Documentation**: Update [CHANGELOG.md](CHANGELOG.md) and [README.md](README.md) when introducing user-facing behavioral changes.

---

## Non-Negotiable Standards for Agent Skills

Every skill authored or contributed under `skills/` must strictly comply with the Open Agent Skills Standard:

### 1. `SKILL.md` Architecture (< 500 Lines)
- **YAML Frontmatter**: Must include `name` (lowercase kebab-case) and a trigger-rich `description` explaining both *what* the skill does and *when* an agent should activate it. Include `metadata` (`author`, `version`, `tags`).
- **Progressive Disclosure**: Keep `SKILL.md` strictly under 500 lines (target: 100–200 lines). Deep rubrics, prompt schemas, and background theory must reside in `references/`.
- **Harness Neutrality**: Use portable paths; avoid hardcoded user paths (`C:\Users\...` or `/Users/name/...`).
- **Harness Compatibility**: Must load cleanly across Google Antigravity, Claude Code, Codex, Copilot CLI, Hermes, OpenClaw, OpenCode, and Pi.

### 2. Deterministic Verification (`scripts/`)
- Every skill must ship with at least one runnable verification script in `scripts/`.
- **Zero External Dependencies**: Scripts must execute using only standard library (Python 3.9+ stdlib or POSIX shell).
- **Predictable Exit Codes**:
  - `0`: Pass / Verification successful.
  - `1`: Findings / Gaps detected.
  - `2`: Invocation / CLI error.

### 3. Zero Hype & Zero Star-Begging
- We strictly ban marketing buzzwords (`revolutionary`, `10x`, `game-changer`, `supercharge`, `unleash`, `next-gen`) and star-begging (`please star`, `drop a star`).
- Contributions must focus on concrete failure modes, measurable Before/After deltas, and technical honesty.

---

## Local Development & Testing Workflow

### 1. Fork & Clone
```bash
git clone https://github.com/<your-username>/career_os.git
cd career_os
git checkout -b feat/your-feature-name
```

### 2. Set Up Virtual Environment
```bash
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cd frontend && npm install && cd ..
```

### 3. Run Quality & Verification Gates
Run the exact test gates executed in our GitHub Actions CI pipeline:

```bash
# 1. Run backend unit & integration tests (86 tests)
python -m pytest

# 2. Run frontend static TypeScript compilation
cd frontend && npx tsc --noEmit && cd ..

# 3. Run deterministic ATS keyword audit tool
python skills/ats-surgeon/scripts/audit_resume.py \
  --resume resumes/sample_resume.md \
  --jd 07_TARGET_JDS/JD_30_Transformation_Coach_AI_Agile.md \
  --format table
```

---

## Pull Request Guidelines

1. **Focused Scope**: Keep pull requests small and single-purpose. Large PRs that mix refactoring with new features will be asked to split.
2. **Commit Hygiene**: Write semantic Conventional Commits:
   - `feat:` for new capabilities or tools
   - `fix:` for bug fixes
   - `docs:` for documentation updates
   - `test:` for adding or updating tests
   - `refactor:` for code restructuring without behavioral change
3. **PR Template**: Complete all sections of `.github/PULL_REQUEST_TEMPLATE.md` including testing evidence.
4. **License Grant**: By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).

---

## Community & Governance

- Read our [Code of Conduct](CODE_OF_CONDUCT.md).
- Understand project roles and the RFC process in [GOVERNANCE.md](GOVERNANCE.md).
- For vulnerability reports, follow [SECURITY.md](SECURITY.md).
