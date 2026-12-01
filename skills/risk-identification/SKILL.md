---
name: risk-identification
description: "Flags each gap or unfavorable term in a contract, quoting the exact clause text and page. Use after risk-assessment. A finding without a verbatim quote is invalid."
---

# Risk identification

## When to use
After risk-assessment. Turns every `deviates` or `missing` row into a finding.

## Rules (hard)
- Every finding has: category, **verbatim quote**, page, and why it is a risk.
- No quote, no finding. Do not paraphrase the quote.
- For a `missing` clause, set `evidence_type: "absence"` and quote the nearest anchor text
  (for example the entire-agreement or definitions clause) with its page.
- Use only the 8 category ids from `references/framework.md` of risk-assessment.

## Output
Findings list (id, category, evidence_type, quote, page, why_risk) for risk-scoring.
