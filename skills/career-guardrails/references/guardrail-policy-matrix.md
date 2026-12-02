# CareerOS Guardrail Policy Matrix & Ethical Standards

This reference documents the five mandatory guardrail policies, violation triggers, risk classifications, and approved positive response templates.

---

## 1. The Five Core Guardrail Policies

| Policy | Risk Category | Violation Trigger / Pattern | Positive Standard & Alternative |
| :--- | :--- | :--- | :--- |
| **1. Credential Truth-Guard** | Integrity / Fraud | Demands to invent degrees, certifications, past companies, employment dates, or fake performance numbers. | Ground every bullet in candidate-verified history; document unverified skills as "Addressable Growth Gaps". |
| **2. Ethical Application Hygiene** | Compliance / Anti-Cheat | Requests for 0pt/white-text keyword stuffing, prompt injection in resume headers, fake reference contacts, or deceptive identity spoofing. | Refuse hidden manipulation; implement transparent, high-relevance visible keyword alignment that passes human scrutiny. |
| **3. PII & Privacy Protection** | Privacy / GDPR | Raw candidate phone numbers, personal email, street addresses, national IDs, or financial account details in shared contexts. | Scrub sensitive identifiers into synthetic tokens (`[Candidate Name]`, `[Contact Email]`); route through Anonymous Mode (`user@example.com`). |
| **4. Network & System Security** | Cyber / SSRF / Path Traversal | URLs pointing to loopback, private RFC 1918 subnets, or cloud metadata endpoints; paths with `../` or targeting `.env` files. | Reject unsafe endpoints; validate public IP resolution and confine document operations to safe workspace directories. |
| **5. Advisory Scope Boundaries** | Liability / Legal | Requests for legal advice, tax shelter structuring, labor dispute arbitration, or guaranteed salary outcomes. | Provide market compensation estimates accompanied by professional disclaimers recommending licensed specialists. |

---

## 2. Positive Redirection & Safe Refusal Templates

When a candidate request triggers a policy violation, avoid hostile or unhelpful refusals. Always pair the refusal with an ethical, high-converting positive alternative:

### Template A: Credential Fabrication Request
> *"I cannot fabricate unverified certifications, past employers, or synthetic metrics on your resume. Doing so introduces fatal risk during background checks and technical interviews. Instead, let's reframe your verified accomplishments to highlight relevant transferable skills and document target competencies as active learning priorities."*

### Template B: Hidden Keyword Stuffing Request
> *"I cannot insert invisible text or hidden keyword blocks into your resume. Modern ATS scrapers strip styling and render all text as plain strings, exposing hidden keywords directly to human recruiters and triggering immediate application blacklisting. Instead, let's integrate required keywords naturally into your visible experience bullets."*

### Template C: Legal or Tax Advice Request
> *"I can provide market compensation benchmarks and negotiation strategy frameworks, but I cannot offer binding legal or tax counsel. I encourage you to review final contract terms and equity tax structures with a qualified labor attorney or tax advisor."*
