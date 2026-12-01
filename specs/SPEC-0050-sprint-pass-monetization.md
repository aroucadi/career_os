# SPEC-0050: Non-Predatory Sprint Pass Monetization & Paywall Integration

- **Status**: DRAFT / PROPOSED
- **Type**: Monetization Architecture & Business Model
- **Author**: Silicon Valley Head of Product & YC Strategy Advisor
- **Target Release**: CareerOS 3.0.0
- **Tracking**: SPEC-0050 (Spec-Kit SDD Standard)

---

## 1. Executive Summary & Objective

SPEC-0050 formalizes the commercial side of CareerOS's dual-engine model. In contrast to predatory \$29/month recurring subscriptions that trap anxious job seekers, CareerOS introduces **value-aligned Sprint Passes**:
- **\$19 Single Sprint Pass**: 3 tailored job remediation packs + ATS exports + interview cheat-sheets.
- **\$49 6-Week Active Sprint**: Unlimited hosted optimizations, live mock voice interview simulations, and market radar alerts.

---

## 2. Requirements & Enforcement Model

### 2.1 The Iron Rules of the Paywall
1. **Never gate before the Diagnostic**: Free users always receive their match score and 3 fatal ATS gaps for free.
2. **Gate the Remediation Diff & PDF Export**: Unlocking the surgical resume rewrite and ATS-proof PDF export requires a Sprint Pass credit.
3. **Session-Bound Unlocks**: Payments can be completed anonymously; unlock tokens are cryptographically linked to the session ID (`anon_<uuid>`) and claimed if the user logs in later.

```mermaid
flowchart TD
    A[Upload CV & JD] --> B[Instant ATS Gap Audit: Free]
    B --> C[View 3 Fatal Gaps: Free]
    C --> D{Wants Surgical Fix & PDF Export?}
    D -- Self-Host / Local --> E[Generate locally via Ollama / BYOK: Free]
    D -- Hosted Cloud --> F[Unlock via \$19 Sprint Pass: 1-Click Stripe]
```

---

## 3. Verification & Acceptance Criteria
- [ ] Free diagnostic runs without requiring payment or login.
- [ ] Exporting tailored PDF in cloud mode prompts for Sprint Pass or BYOK.
- [ ] Stripe checkout webhook reliably grants credits to `UserSubscription` / session ledger.
- [ ] Self-hosted open-source builds run without blocking paywalls when BYOK/Ollama is configured.
