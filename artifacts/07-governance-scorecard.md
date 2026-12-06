# 07 · AI Governance Scorecard

**Audience:** board · **Cadence:** quarterly after Day 90 · **Status:** draft

Five systems × six pillars, with remediation sequenced across both jurisdictions. This is the capstone: the one page that says where the company is and what happens next. Facts: [company brief](../reference/company-brief.md).

---

## Scoring scale

| Score | Level | Meaning |
|---|---|---|
| 0 | Nonexistent | No control, no awareness |
| 1 | Ad-hoc | Happens when someone remembers |
| 2 | Defined | Documented, owned, repeatable |
| 3 | Measured | Evidenced, monitored, reported |
| 4 | Optimised | Continuously improved against targets |

## 1. Day 1 baseline

| System | Accountability | Risk mgmt | Transparency | Fairness | Privacy | Compliance | Mean |
|---|---|---|---|---|---|---|---|
| CreditDecision | 0 | 0 | 0 | 0 | 1 | 1 | **0.3** |
| FraudScore | 1 | 0 | 0 | 0 | 0 | 0 | **0.2** |
| SupportBot | 1 | 0 | 0 | <!-- TODO --> | 0 | 0 | <!-- TODO --> |
| CVScreen | 0 | 0 | 0 | 0 | 0 | 0 | **0.0** |
| CopyGen | 0 | 0 | 0 | n/a | 0 | 0 | **0.0** |
| **Pillar mean** | <!-- TODO --> | | | | | | |

<!-- TODO: justify each score in one line — a scorecard the board cannot interrogate is decoration. Scores above are first-pass; confirm against the Day 1 baseline in the company brief §6. -->

## 2. Day 90 target

| System | Accountability | Risk mgmt | Transparency | Fairness | Privacy | Compliance | Mean |
|---|---|---|---|---|---|---|---|
| CreditDecision | 2 | 2 | 3 | <!-- TODO --> | 2 | 2 | <!-- TODO --> |
| FraudScore | 2 | 3 | 2 | <!-- TODO --> | 2 | 2 | |
| SupportBot | 2 | 2 | 3 | | 2 | 2 | |
| CVScreen | 2 | 2 | 2 | <!-- TODO: audit commissioned, not complete — cap the score honestly --> | 2 | 2 | |
| CopyGen | 2 | 2 | 2 | n/a | 2 | 2 | |

**Commitment to the board:** Defined on all six pillars, Measured on at least three. <!-- TODO: name which three, and the evidence for each -->

## 3. Prioritised remediation

| # | Action | System | Pillar | Jurisdiction driver | Effort | Owner | Target | External deadline |
|---|---|---|---|---|---|---|---|---|
| 1 | Execute SCCs + TIA | FraudScore | Privacy | EU — GDPR Ch. V | M | <!-- TODO --> | Day 30 | Contract renewal |
| 2 | Block auto-renewal, open renegotiation | FraudScore | Compliance | EU + US | S | Finance + me | Day 30 | Notice window |
| 3 | Candidate AI disclosure | CVScreen | Transparency | US — NYC LL144 · EU — Art. 13/22 | S | People | Day 45 | In arrears |
| 4 | Commission independent bias audit | CVScreen | Fairness | US — NYC LL144 | M | People + me | Day 60 | In arrears |
| 5 | Assign owners to all 5 systems | All | Accountability | Both | S | CCO | Day 30 | — |
| 6 | Model card for CreditDecision | CreditDecision | Transparency | EU — Art. 11/Annex IV | M | Lead DS + me | Day 30 | — |
| 7 | AI disclosure + output validation | SupportBot | Transparency | EU — Art. 50 · US — UDAAP | M | Product + Eng | Day 75 | — |
| 8 | Bias testing method for CreditDecision | CreditDecision | Fairness | US — ECOA · EU — Art. 10 | L | DS + counsel | Day 90 | — |
| 9 | Register and consolidate shadow AI | CopyGen | Accountability | Both | S | Marketing + IT | Day 45 | — |
| 10 | Audit logging + retention on high-risk systems | CreditDecision, FraudScore, CVScreen | Risk mgmt | EU — Art. 12 | M | CTO | Day 90 | — |
| 11 | Refresh CreditDecision TIA | CreditDecision | Privacy | EU — Ch. V | M | EU counsel | Day 90 | — |
| 12 | Art. 22 human review with authority to overturn | CreditDecision, CVScreen | Compliance | EU — Art. 22 | L | <!-- TODO --> | <!-- TODO --> | 3 open requests |

<!-- TODO: sequencing rule — external deadlines first, then items that unblock others (owners before model cards), then everything else by exposure. State the rule so the board sees the logic, not just the list. -->

## 4. What is explicitly deferred

Saying this out loud is what makes the rest credible.

| Deferred | Why | Revisit |
|---|---|---|
| ISO 42001 certification | Not achievable in 90 days; needs a standing management system first | <!-- TODO --> |
| CreditDecision model remediation | Cannot remediate before the bias testing method exists | After item 8 |
| Separate EU model or thresholds | <!-- TODO --> | <!-- TODO --> |
| Permanent AI governance team | Budget and the CDO hire | <!-- TODO --> |

## 5. Program metrics

| Metric | Day 1 | Day 90 | Source |
|---|---|---|---|
| Inventory coverage | 0% | <!-- TODO --> | [02](02-ai-inventory.md) |
| High-risk systems with a model card | 0/3 | 3/3 | [02](02-ai-inventory.md) |
| Systems with a named owner | 0/5 | 5/5 | [02](02-ai-inventory.md), [08](08-raci-matrix.md) |
| Median days intake → decision | n/a | ≤ 10 | Council log |
| Open high risks past due | — | 0 | Risk register |
| Open regulatory complaints | 7 | <!-- TODO --> | Legal |
| Controls implemented / in scope | <!-- TODO --> | | [crosswalk](../reference/framework-crosswalk.md) |
