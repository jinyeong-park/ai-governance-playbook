# 01 · AI Risk Map

**Audience:** board and executive team · **Deliverable:** one page plus method · **Status:** draft

Classifies all five production AI systems under EU AI Act tiers, with parallel mapping to the US frameworks that reach the same systems. Facts: [company brief](../reference/company-brief.md).

The classification is only defensible if the **method** is repeatable by someone else. §1 is the method; §2 is the result.

---

## 1. The method (30–60 minutes per system)

EU AI Act — Regulation (EU) 2024/1689, in force August 2024. Four tiers:

| Tier | Provision | Position |
|---|---|---|
| **Unacceptable** | Art. 5 | Banned outright. No compliance pathway. |
| **High** | Art. 8–15 | Allowed with full obligations. |
| **Limited** | Art. 50 | Allowed. AI use must be disclosed. |
| **Minimal** | — | Allowed. No mandatory obligations. |

**Enforcement dates** (as stated in the course material — verify against current law before external use): unacceptable-risk bans from Feb 2025 · GPAI obligations from Aug 2025 · high-risk full compliance by Aug 2026 · high-risk in regulated products by Aug 2027. <!-- TODO: date-verification pass; today's date is past several of these -->

### Seven steps

| Step | What you do |
|---|---|
| 1 · Describe it | Two sentences, plain language. Name the owner. Note lifecycle stage (build / production / retiring). |
| 2 · Who is affected | Who, what changes for them, how many, which geographies, which vulnerable groups. |
| 3 · Unacceptable check | Match Art. 5. **Any match = banned. Stop. Escalate same day.** |
| 4 · High-risk check | Match Art. 6–7 and Annex III. **Any match = High Risk. Skip step 5.** |
| 5 · Score, only if still unclear | Severity × Likelihood, 1–5 each. |
| 6 · Map the rules | Every law that applies by geography and sector. The tier shapes controls; the rules name specifics. |
| 7 · Document and sign off | Tier, reasoning, required controls, owner sign-off. Store with the model card. Review annually. |

**Step 3 — Art. 5 checks:** social scoring · real-time remote biometric ID in public spaces · subliminal or manipulative techniques causing harm · exploiting vulnerabilities (age, disability, economic situation) · predictive policing on profiling alone · emotion recognition in workplaces or schools · untargeted scraping of facial images.

**Step 4 — Annex III categories:** credit and lending · hiring, CV screening, employee evaluation · healthcare triage · access to benefits, insurance, housing, education · law enforcement risk scoring · border control · safety components in regulated products · critical infrastructure · biometric identification or categorisation.

### Step 5 scoring grid

| Score | Severity | Example | | Score | Likelihood | Example |
|---|---|---|---|---|---|---|
| 5 | Catastrophic | Physical harm, fundamental rights breach | | 5 | Almost certain | Happens today, or controls clearly insufficient |
| 4 | Major | Wrongful denial of credit, employment, or insurance | | 4 | Likely | Plausible from training data or peer experience |
| 3 | Moderate | Recoverable customer harm; reputational exposure | | 3 | Possible | Real risk, not yet observed, controls partially help |
| 2 | Minor | User inconvenience, no external complaint | | 2 | Unlikely | Edge cases; controls cover main failure paths |
| 1 | Negligible | No meaningful impact; errors caught first | | 1 | Rare | Hard to construct a plausible scenario |

**Severity × Likelihood → 16+ = High · 9–15 = Limited · 1–8 = Minimal.**

**The order matters.** Step 4 governs the tier. The score is a tie-breaker for unclear cases, not an override — see SupportBot in §2, which scores 16 and stays Limited because no Annex III category matches. Getting that backwards is the most common classification error.

---

## 2. The map

| System | Tier | Basis | Step 5 score | NIST AI RMF focus | Colorado AI Act | NYC LL144 | Priority |
|---|---|---|---|---|---|---|---|
| CreditDecision | **HIGH** | Annex III, point 5(b) — creditworthiness of natural persons | n/a (step 4 match) | MEASURE (bias), MANAGE (oversight) | Consequential decision — lending | n/a | 3rd |
| FraudScore | **HIGH** | Annex III, point 5(c) — access to essential financial services | n/a (step 4 match) | GOVERN 6 (third party), MAP 4 | <!-- TODO --> | n/a | **1st** |
| CVScreen | **HIGH** | Annex III, point 4(a) — employment, recruitment, selection | n/a (step 4 match) | MEASURE 2.11 (bias) | Consequential decision — employment | **In arrears** — annual independent bias audit + candidate notice | 2nd |
| SupportBot | **LIMITED** | Art. 50(1) — direct user interaction. No Annex III match. | **16** (severity 4 × likelihood 4) | MANAGE 4 (disclosure) | <!-- TODO --> | n/a | 4th |
| CopyGen | **MINIMAL** | No Annex III category | **6** (severity 3 × likelihood 2) | GOVERN 3 (policy), GOVERN 6 (procurement) | n/a | n/a | 5th |

**Tier counts:** 3 HIGH · 1 LIMITED · 1 MINIMAL. None had been formally classified before this exercise.

### Reasoning, in shorthand

- **CreditDecision.** Step 4 yes — Annex III 5(b). Rules: AI Act Art. 8–15, GDPR Art. 22, Consumer Credit Directive (EU); ECOA, FCRA, CFPB adverse action (US). Top gaps: no model card, no bias audit, no formal owner, three unresolved Art. 22 complaints.
- **FraudScore.** Step 4 yes — Annex III 5(c), access to essential services. Rules: AI Act, PSD2, GDPR Ch. V. Critical gap: EU customer data flows to the vendor's US servers with no SCCs and no Transfer Impact Assessment.
- **CVScreen.** Step 4 yes — Annex III 4(a). Rules: AI Act, GDPR Art. 22 for EU candidates, NYC LL144 (bias audit in arrears), Colorado AI Act, federal EEOC. Two EEOC complaints already filed.
- **SupportBot.** Step 4 no — does not itself decide credit or access. Step 5: severity 4 (the March incident confirmed the failure mode), likelihood 4 (no PII scanning, no output validation) = **16**. Classified **LIMITED** under Art. 50, with high-risk-equivalent controls applied for operational and reputational exposure. See [05](05-genai-controls-supportbot.md).
- **CopyGen.** Step 4 no. Step 5: severity 3 × likelihood 2 = **6** → MINIMAL. The real issue is a governance failure (shadow IT, uncontrolled procurement), not the tier. Watch TILA and EU consumer credit advertising rules after the "Get cash today!" incident.

---

## 3. Why tier is not the same as priority

Tier drives *obligations*. Priority is driven by live legal exposure, contract dates, and blast radius. The two diverge here:

| System | Tier | Priority | Why they differ |
|---|---|---|---|
| FraudScore | HIGH | **1st** | Cross-border transfer with no SCCs is a live GDPR Chapter V problem on a contract that auto-renews. The deadline is set by someone else. |
| CVScreen | HIGH | 2nd | Bias audit obligation already in arrears; two EEOC complaints filed. Smallest volume, largest per-decision legal risk. |
| CreditDecision | HIGH | 3rd | Largest customer impact and three Art. 22 requests, but no external clock forcing a date. |
| SupportBot | LIMITED | 4th — with high-risk-equivalent controls | Tier understates it: already made a regulated financial promise. |
| CopyGen | MINIMAL | 5th | Lowest model risk, but the cleanest case for policy and procurement controls — cheap to fix and useful as a precedent. |

<!-- TODO: confirm sequencing with the CCO. Jonas (CTO) will ask why engineering effort goes to a vendor system first — the answer is that it is the only item with an externally set deadline. -->

## 4. Hard call — CVScreen: pause, or audit and keep running?

| Option | Cost | Risk retained | Stakeholder impact |
|---|---|---|---|
| Pause for all hires | <!-- TODO --> | <!-- TODO --> | Four hiring managers lose a tool they chose; Head of People exposed on hiring velocity |
| Pause for NY and EU hires only | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |
| Keep running, commission the audit, add disclosure now | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

**Decision:** <!-- TODO -->
**Reasoning:** <!-- TODO -->
**What I traded away:** <!-- TODO -->

## 5. Dual-jurisdiction exposure for the board

| | US | EU | Combined |
|---|---|---|---|
| Systems in scope | <!-- TODO --> | <!-- TODO --> | 5 (a 6th is pending — see [02](02-ai-inventory.md)) |
| Open complaints | 2 EEOC, 2 CFPB | 3 GDPR Art. 22 | 7 |
| Maximum statutory exposure | <!-- TODO --> | AI Act: up to EUR 35M or 7% of global turnover · GDPR: up to 4% | <!-- TODO --> |
| Expected-loss estimate | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |

<!-- TODO: state which number the board is reading. Maximum statutory exposure and expected loss differ by orders of magnitude, and presenting the first as if it were the second destroys credibility on the second slide. -->

## 6. Assumptions

| Assumption | Why | Who confirms |
|---|---|---|
| <!-- TODO --> | | |

## 7. Sign-off

| | |
|---|---|
| Classified by | <!-- TODO --> |
| Reviewed by | <!-- TODO: CCO --> |
| EU co-sign | <!-- TODO: EU MD, for EU-affecting systems --> |
| Date | <!-- TODO --> |
| Next review | Annually, or on material change (new version, new jurisdiction, new data category, new use case) |
