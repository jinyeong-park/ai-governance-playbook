# 01 · AI Risk Map

**Audience:** board and executive team · **Deliverable:** one page · **Status:** draft

Classifies all five production AI systems under EU AI Act tiers, with parallel mapping to the US frameworks that reach the same systems. Facts: [company brief](../reference/company-brief.md).

---

## 1. The map

| System | EU AI Act tier | Basis | NIST AI RMF focus | Colorado AI Act | NYC LL144 | Net risk rank |
|---|---|---|---|---|---|---|
| CreditDecision | **HIGH** | Annex III 5(b) — creditworthiness of natural persons | MEASURE (bias), MANAGE (oversight) | Consequential decision — lending | n/a | <!-- TODO --> |
| FraudScore | **HIGH** | Access to financial services; deployer obligations via Dublin entity | GOVERN 6 (third party), MAP 4 | <!-- TODO --> | n/a | <!-- TODO --> |
| CVScreen | **HIGH** | Annex III 4(a) — employment, recruitment, selection | MEASURE 2.11 (bias) | Consequential decision — employment | **In arrears** — annual independent bias audit + candidate notice | <!-- TODO --> |
| SupportBot | **LIMITED** | Art. 50 transparency; not an Annex III use case | MANAGE 4 (disclosure) | <!-- TODO --> | n/a | <!-- TODO --> |
| CopyGen | **MINIMAL** | No Annex III use case | GOVERN 3 (policy), GOVERN 6 (procurement) | n/a | n/a | <!-- TODO --> |

**Tier counts:** 3 HIGH · 1 LIMITED · 1 MINIMAL

## 2. Why formal tier is not the same as priority

Tier drives *obligations*. Priority is driven by live legal exposure, contract dates, and blast radius. The two diverge here:

| System | Tier | Priority | Why they differ |
|---|---|---|---|
| FraudScore | HIGH | **1st** | Cross-border transfer with no SCCs is a live GDPR Chapter V problem, on a contract that auto-renews. Remediation has a deadline set by someone else. |
| CVScreen | HIGH | 2nd | Bias audit obligation already in arrears; two EEOC complaints filed. Smallest volume, largest per-decision legal risk. |
| CreditDecision | HIGH | 3rd | Largest customer impact and three Art. 22 requests, but no external clock forcing a date. |
| SupportBot | LIMITED | 4th — with high-risk-equivalent controls | Tier understates it: already made a regulated financial promise. See [05](05-genai-controls-supportbot.md). |
| CopyGen | MINIMAL | 5th | Lowest model risk, but it is the cleanest case for policy and procurement controls, so it is cheap to fix and useful as a precedent. |

<!-- TODO: confirm sequencing with the CCO; Jonas (CTO) will ask why engineering effort goes to a vendor system first -->

## 3. Hard call — CVScreen: pause, or audit and keep running?

| Option | Cost | Risk retained | Stakeholder impact |
|---|---|---|---|
| Pause the tool for all hires | <!-- TODO --> | <!-- TODO --> | Four hiring managers lose a tool they chose; Head of People exposed on hiring velocity |
| Pause for NY and EU hires only, keep elsewhere | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |
| Keep running, commission the bias audit, add disclosure now | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

**Decision:** <!-- TODO -->
**Reasoning:** <!-- TODO -->
**What I traded away:** <!-- TODO -->

## 4. Dual-jurisdiction exposure for the board

| | US | EU | Combined |
|---|---|---|---|
| Systems in scope | <!-- TODO --> | <!-- TODO --> | 5 |
| Open complaints | 2 EEOC, 2 CFPB | 3 GDPR Art. 22 | 7 |
| Quantified exposure | <!-- TODO: method + range --> | <!-- TODO --> | <!-- TODO --> |

<!-- TODO: state the quantification method explicitly (max statutory exposure vs expected loss) so the board knows which number it is reading -->

## 5. Assumptions

| Assumption | Why | Who confirms |
|---|---|---|
| <!-- TODO --> | | |
