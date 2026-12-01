# Project Governance

## Overview

CareerOS is an open-source, privacy-preserving AI career operating system. This document outlines the governance model, roles, and decision-making framework guiding the project's evolution.

---

## Roles & Responsibilities

### Project Lead & Benevolent Maintainer
- **Current Lead**: Alaa Eddine Roucadi (`@aroucadi`)
- Holds final decision-making authority on architectural direction, public API contracts, and release tagging.
- Manages security advisories, release distribution, and core infrastructure credentials.

### Core Maintainers
- Review, approve, and merge community pull requests.
- Ensure strict adherence to the Open Agent Skills Standard (`SKILL.md` frontmatter, `< 500` lines, zero external pip dependencies).
- Maintain CI pipeline green status and test coverage gates ($\ge 80$ unit and integration tests).

### Contributors
- Anyone who submits an issue, feature request, documentation clarification, or pull request.
- Must adhere to [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Decision-Making & RFC Process

For non-trivial structural changes (such as adding new third-party integrations, breaking schema changes, or introducing new agent skills):
1. **Open an RFC Issue**: Start a GitHub Issue titled `[RFC] <Proposal Name>`.
2. **Context & Motivation**: Explain the exact problem, the alternative architectures considered, and the security/privacy implications.
3. **Consensus & Review**: Maintainers and community members provide feedback over a 7-day review window.
4. **Approval**: Once consensus is achieved, the feature is scheduled for a milestone branch.
