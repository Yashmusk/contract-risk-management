# Risk framework (single source of truth)

Every contract is checked against the same 8 categories and scored the same way,
so results are comparable across the set. Perspective = the side we represent
(buyer or supplier). If not given, assume **buyer**.

## Step 1: Categories (what we check)

| Category | What "good" looks like for us | Typical red flag |
|---|---|---|
| liability | Capped, mutual, excludes indirect losses | Unlimited liability on our side |
| indemnity | Mutual, limited to third-party claims | One-way indemnity in their favor |
| termination | Termination for convenience with notice | No exit except for breach |
| renewal | Notice before auto-renewal | Silent auto-renewal with price increase |
| payment | Clear terms, 45 to 60 days | Penalties or unclear price escalators |
| intellectual_property | We own what we pay for | Supplier keeps rights to deliverables |
| data_privacy | Data protection terms and breach notice | No data clauses for personal data |
| compliance_governing_law | Our preferred law and venue | Unfamiliar jurisdiction or missing anti-bribery terms |

Category ids above (snake_case) are the only allowed values in every JSON output.

## Step 2: Identification
Each finding records: contract, category, exact clause text quoted, page number, why it is a risk.
A finding without a verbatim quote and page is rejected.

## Step 3: Scoring
likelihood (1-5) x impact (1-5) = score 1-25.
- High: 15 to 25. Must be fixed before signature.
- Medium: 8 to 14. Negotiate if possible.
- Low: 1 to 7. Accept and monitor.

## Step 4: Mitigation
One action per risk, plus owner role and suggested wording:
redline | fallback | escalate | accept (accept needs a reason).
