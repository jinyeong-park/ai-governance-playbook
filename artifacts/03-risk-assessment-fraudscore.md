# 03 · Risk Assessment · FraudScore (AI-002)

**Tier:** HIGH · **Vendor:** *Sentrel Defense* (fictional), Boston · **Contract:** signed 2022, 3-year term, **auto-renews** · **Cost:** USD 380,000/yr · **Status:** draft

Scope: bias, privacy, vendor risk, and the cross-border transfer gap. Facts: [company brief](../reference/company-brief.md) §5.2.

---

## 1. Why this system is first

Every transaction passes through it — ~4M/day. It is the only system whose remediation clock is set by someone else: the contract auto-renews, and an EU→US flow is running with **no Standard Contractual Clauses and no Transfer Impact Assessment**. That is a live GDPR Chapter V problem that has not been escalated.

| | |
|---|---|
| Blast radius | Every US and EU customer transaction; a false block denies access to funds |
| Legal exposure | GDPR Ch. V (transfer), Art. 28 (processor terms); EU AI Act deployer obligations via the Dublin entity |
| Contract leverage | **Renewal is the only moment with leverage.** <!-- TODO: confirm renewal date and notice window --> |
| Visibility into the model | None. Vendor SOC 2 Type II (2023); no model card, no ISO 42001 evidence. |

## 2. Risk register

| ID | Risk | Likelihood | Impact | Inherent | Control (crosswalk) | Residual | Owner | Due |
|---|---|---|---|---|---|---|---|---|
| R-01 | EU personal data transferred to US with no SCCs and no TIA | High — it is happening now | High — Ch. V enforcement, CBI scrutiny | **Critical** | AN-07 — execute SCCs, complete TIA | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |
| R-02 | Processor terms do not meet Art. 28 (generic US-style DPA) | High | High | **High** | AN-06 — renegotiate DPA at renewal | <!-- TODO --> | | |
| R-03 | No audit rights — cannot verify any vendor claim | Certain | Medium | **High** | AN-06 — audit clause at renewal | | | |
| R-04 | Undetected bias in fraud scoring by geography or device | Unknown — untested | High — denies access to financial services | **High** | AT-02 — disparity testing on outcomes | | | |
| R-05 | Contract auto-renews before remediation is agreed | Medium | High — leverage lost for 3 years | **High** | AG-04 — diarise notice date, block auto-renewal | | | |
| R-06 | No model card; cannot answer a regulator on how decisions are made | Certain | Medium | **Medium** | AM-02 — vendor-supplied documentation | | | |
| R-07 | No drift monitoring; degradation invisible | Medium | Medium | **Medium** | AT-06 | | | |
| R-08 | Single vendor, no fallback — removal would stop fraud screening | Low | High | **Medium** | AN-08 — decommission/fallback plan | | | |
| R-09 | Rules engine thresholds set outside governance; a block is a consequential decision | <!-- TODO --> | | | AN-03 | | | |

<!-- TODO: rate residual risk only after the control is actually agreed — not aspirationally -->

## 3. Transfer Impact Assessment — what is needed

| Step | Status | Note |
|---|---|---|
| Map the data actually sent (not what the contract says) | <!-- TODO --> | Transaction metadata, customer ID, behavioural signals |
| Identify the transfer mechanism | **Missing** | No SCCs at all for this flow |
| Assess US law exposure for the vendor's category of service | <!-- TODO --> | With EU counsel |
| Supplementary measures | <!-- TODO --> | Pseudonymisation of customer ID? Encryption with EU-held keys? |
| Document the conclusion and the residual risk accepted | <!-- TODO --> | Signed by the EU MD, not only by me |

**Also stale elsewhere:** CreditDecision's TIA is two years old and predates relevant CJEU rulings; SupportBot has no current TIA. Fix the method once, apply it three times.

## 4. Bias assessment on a vendor black box

The vendor will not disclose the model. Testing has to happen on **outcomes**, not internals.

| Approach | What it can show | Limits |
|---|---|---|
| Outcome disparity by geography, device, and transaction corridor | Whether blocks concentrate on a population | Cannot attribute cause |
| False-positive review of blocked-then-reversed transactions | Where the system is wrong, and for whom | Only covers customers who complained |
| <!-- TODO --> | | |

<!-- TODO: proxy analysis here is sensitive — blocking a customer's transactions is an access-to-services harm. Decide with counsel what characteristics can be analysed. -->

## 5. Negotiation position for renewal

| Ask | Why it matters | Fallback if refused |
|---|---|---|
| EU SCCs + agreed TIA support | R-01 | <!-- TODO: EU data to a separate EU-resident deployment? --> |
| Art. 28-compliant DPA, subprocessor list, notification of changes | R-02 | <!-- TODO --> |
| Audit rights, annual | R-03 | Third-party attestation to an agreed scope |
| Model documentation sufficient for Annex IV | R-06 | <!-- TODO --> |
| Breach and incident notification within a defined window | AN-05 | <!-- TODO --> |
| Exit assistance and data deletion certificate | R-08 | <!-- TODO --> |

**Walk-away position:** <!-- TODO — and who has the authority to exercise it -->

## 6. Decision

**Recommendation:** <!-- TODO -->
**Residual risk accepted, by whom:** <!-- TODO -->
**Review date:** <!-- TODO -->
