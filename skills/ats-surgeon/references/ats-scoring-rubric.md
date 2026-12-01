# ATS Scoring Rubric & Keyword Optimization Standards

This reference details the four scoring dimensions and deterministic rules applied by the `ats-surgeon` skill.

---

## 1. The Four Scoring Dimensions

| Dimension | Weight | Target Criteria | Scoring Thresholds |
| :--- | :---: | :--- | :--- |
| **1. Technical Competencies** | 35% | Exact matching of frameworks, architectures, databases, and programming languages cited in the requisition. | - **100%**: All mandatory technologies present.<br>- **70%**: Core stack present, minor secondary tooling missing.<br>- **< 50%**: Critical runtime or architectural methodology absent. |
| **2. Domain Context** | 25% | Industry-specific operational vocabulary (e.g., Telco OSS/BSS, FinOps, Open Banking, EU AI Act, ISO 27001). | - **100%**: Direct domain nomenclature used in context.<br>- **50%**: Adjacent industry terminology.<br>- **0%**: Generic software engineering vocabulary. |
| **3. Leadership & Telemetry** | 25% | Concrete, verified operational scale metrics (squad count, engineering headcount, budget, latency reduction). | - **100%**: 3+ verified quantitative achievements.<br>- **50%**: Relative metrics (percentages only).<br>- **0%**: Qualitative claims without numbers. |
| **4. Certifications & Governance** | 15% | Formal certifications (SAFe, PMP, AWS Solutions Architect) and regulatory compliance standards. | - **100%**: Exact certification match.<br>- **50%**: Equivalent experience without formal badge.<br>- **0%**: No governance awareness demonstrated. |

---

## 2. Truth-Guarded Reframing Rules

When synthesizing bullet point diffs:
1. **Never Invent Facts**: Retain the underlying verified achievement (e.g. "Migrated 7 squads to CI/CD").
2. **Foreground Relevant Vocabulary**: Align verbs and nouns with the target mandate (e.g. "Orchestrated agentic SDLC pipelines across 7 banking squads").
3. **Eliminate Synthetic AI Clichés**: Ban filler phrases such as *spearheaded*, *dynamic results-driven*, *testament to*, *leveraged synergistically*.
