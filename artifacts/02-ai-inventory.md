# 02 · AI System Inventory

**Audience:** AI Governance Council · **Review cadence:** quarterly · **Status:** draft

The register of record. A system that is not here is not approved to run. Facts: [company brief](../reference/company-brief.md).

---

## Register

| ID | System | Purpose | Tier | Built/bought | Jurisdictions | Volume | Model / provider | Personal data | Transfer out of EEA | Owner | Model card | Last review | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI-001 | CreditDecision | Instant credit decisioning | HIGH | Built | US, EU | ~8,000/day | Gradient-boosted trees, in-house | Transaction, demographic, bureau | Yes — EU→US, SCCs in place, TIA stale | <!-- TODO: assign --> | Missing | Never | In production |
| AI-002 | FraudScore | Transaction fraud scoring | HIGH | Bought — *Sentrel Defense* | US, EU | ~4M/day | Vendor, undisclosed | Transaction metadata, customer ID, behavioural | Yes — **no SCCs, no TIA** | Head of Eng, Payments | Missing | Never | In production |
| AI-003 | SupportBot | Customer service chatbot | LIMITED | Built on third-party LLM API | US, EU | ~15,000 conv/day | Third-party LLM | Messages, account details, history | Yes — no current TIA | Head of Product (nominal) | Missing | Never | In production |
| AI-004 | CVScreen | CV screening / fit score | HIGH | Bought — *MeritFlow* | US, EU, UK | ~200/month | Vendor, undisclosed | Candidate CVs | Yes — undocumented | <!-- TODO: assign --> | Missing | Never | In production |
| AI-005 | CopyGen | Marketing copy generation | MINIMAL | Bought — consumer-tier SaaS, shadow IT | US, EU | 11 users daily | Consumer LLM plans | Segment descriptions (sometimes personal data) | Yes — consumer-tier, no enterprise terms | Head of Marketing (nominal) | n/a | Never | **Unapproved** |

## Fields every entry must carry

<!-- Keep this list stable — it is what makes the register auditable -->

1. Owner (named individual, acknowledged by their manager)
2. Purpose and the decision the system influences
3. Risk tier and the provision it is based on
4. Build/buy, and vendor plus contract reference if bought
5. Jurisdictions where output affects people
6. Personal data categories, and lawful basis
7. Transfers outside the EEA, and the mechanism
8. Model type and provider
9. Controls in place, keyed to the [crosswalk](../reference/framework-crosswalk.md)
10. Model card link and last review date
11. Decommission path

## Discovery process

Shadow IT is the default state, not the exception — CopyGen was found on personal credit cards. Inventory completeness needs a repeatable sweep, not a one-time census.

| Source | What it surfaces | Cadence | Owner |
|---|---|---|---|
| Expense and card reports, searched for AI vendors | Shadow IT like CopyGen | Monthly | <!-- TODO --> |
| SSO and OAuth grant logs | Tools connected to company accounts | Monthly | <!-- TODO --> |
| Procurement and contract review | Bought systems | At contract | <!-- TODO --> |
| Department head attestation | Tools nobody logged | Quarterly | <!-- TODO --> |
| Network egress to known AI API endpoints | Built systems nobody registered | <!-- TODO --> | <!-- TODO --> |

<!-- TODO: the brief says there is more to discover in marketing and HR — run the sweep before claiming 100% coverage -->

## Open items

| Item | System | Owner | Due |
|---|---|---|---|
| Assign a formal owner | AI-001, AI-004 | CCO | Day 30 |
| <!-- TODO --> | | | |
