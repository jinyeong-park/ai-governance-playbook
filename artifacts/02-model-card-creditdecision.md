# Model Card · CreditDecision (AI-001)

**Tier:** HIGH — EU AI Act Annex III 5(b) · **Owner:** <!-- TODO --> · **Version:** <!-- TODO --> · **Status:** draft

*First model card in the company's history. Structure follows the eight canonical model-card sections, which also satisfy EU AI Act Annex IV technical documentation and NIST AI RMF MAP, so one document serves all three.*

**Three rules for this document:** one page, or nobody reads it — link out for technical detail. Written for the next person (a new engineer, a compliance officer, a regulator), not for the team who built it. Versioned and dated at every material change — a card describing v1.0 while v3.2 is in production is worse than no card, because it creates false confidence.

Sections: 1 overview · 2 what it does · 3 intended use · 4 training data · 5 performance · 6 known risks · 7 controls and oversight · 8 review and approval.

---

## 1. Overview

| | |
|---|---|
| System | CreditDecision |
| Decision it makes | Approve or decline instant credit, and set a limit, up to USD 5,000 / EUR 4,500 |
| Who is affected | App users applying for instant credit — ~8,000/day (US 6,200 · EU 1,800) |
| Deployed since | 2022 |
| Business owner | <!-- TODO: owns the outcome, authority to pause — see RACI --> |
| Technical owner | Lead Data Scientist (de facto; can change or stop the system) |
| Intended use | <!-- TODO --> |
| Out-of-scope use | <!-- TODO: e.g. not for collections prioritisation, not for pricing --> |

## 2. Model

| | |
|---|---|
| Type | Gradient-boosted trees |
| Training data | ~4 years of customer repayment, transaction, and demographic data |
| Features | <!-- TODO: full list; the brief does not document it — AM-03 gap --> |
| Target variable | <!-- TODO --> |
| Retraining | Quarterly |
| Deployment | Single global model for US and EU |
| Performance | <!-- TODO: AUC/KS, approval rate, default rate, by segment --> |

**Single global model, two legal regimes.** <!-- TODO: assess whether one model can satisfy both ECOA and GDPR/AI Act requirements, or whether the EU population needs a separate model or separate thresholds -->

## 3. Data

| Category | Source | Lawful basis (EU) | US treatment |
|---|---|---|---|
| Transaction history | Internal | <!-- TODO --> | <!-- TODO --> |
| Demographics incl. ZIP/postcode, age | Customer-provided | <!-- TODO --> | ZIP is a known proxy for protected characteristics — see §5 |
| Employment status | Self-reported | <!-- TODO --> | <!-- TODO --> |
| Credit bureau | Third-party pull | <!-- TODO --> | FCRA permissible purpose |

**Cross-border:** EU customer data is processed in San Francisco. SCCs in place; the Transfer Impact Assessment is two years old and predates relevant CJEU rulings. → control AN-07, remediation in [03](03-risk-assessment-fraudscore.md) §TIA.

## 4. Human oversight

| | |
|---|---|
| Today | Manual review queue for customers who appeal a denial. No proactive review. |
| GDPR Art. 22 position | <!-- TODO: is this solely automated processing? The appeals queue is post-hoc, so it probably does not cure Art. 22 on its own --> |
| Art. 22 history | 3 requests in six months, all resolved by manual override, **no root cause analysis** |
| Target control (AN-03) | <!-- TODO: reviewer with authority to overturn, pre-notification, SLA --> |
| Adverse action notice (AN-04) | 2 CFPB complaints allege deficiencies. <!-- TODO: assess current notice against ECOA/FCRA reason-code requirements --> |

## 5. Fairness

No bias audit since launch. ZIP/postcode and age are in the feature set.

| Test | Protected characteristic | Method | Threshold | Result |
|---|---|---|---|---|
| Approval rate disparity | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | Not run |
| Limit disparity | | | | Not run |
| Proxy analysis (ZIP, age) | | | | Not run |

<!-- TODO: in the US, collecting protected-class data for lending bias testing is itself constrained (ECOA/Reg B); state the chosen method — BISG proxy, or bureau-supplied — and have counsel confirm before running -->

## 6. Monitoring

| Signal | Threshold | Alert to | In place |
|---|---|---|---|
| Approval-rate drift | <!-- TODO --> | | No |
| Default-rate drift | <!-- TODO --> | | No |
| Disparity metric drift | <!-- TODO --> | | No |
| Volume anomaly | <!-- TODO --> | | No |

## 7. Known limitations and risks

| Limitation | Impact | Mitigation |
|---|---|---|
| Self-reported employment status is unverified | <!-- TODO --> | <!-- TODO --> |
| No documentation in two years; de facto owner is the only person who knows the model | Key-person risk; cannot answer a regulator without him | <!-- TODO --> |
| <!-- TODO --> | | |

## 8. Review and approval

| | |
|---|---|
| Prepared by | <!-- TODO --> |
| Reviewed by | <!-- TODO: CCO --> |
| Approved by | <!-- TODO: the A on deployment — see [08-raci-matrix.md](08-raci-matrix.md) --> |
| Date of last review | <!-- TODO --> |
| Next scheduled review | <!-- TODO: annually, or sooner on retraining with new data sources, or if the bias audit produces material findings --> |
| Open actions | (1) Commission bias audit across US protected classes and EU equivalents. (2) Refresh the Transfer Impact Assessment. (3) Add drift monitoring between retraining cycles. |

## 9. Change log

| Date | Version | Change | Approved by |
|---|---|---|---|
| <!-- TODO --> | | | |
