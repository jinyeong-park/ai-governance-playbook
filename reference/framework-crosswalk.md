# Framework Crosswalk

One control set, mapped to every framework Athena Pay is answerable to. The point of the crosswalk is that **a control is implemented once and evidenced many times** — Athena Pay does not run a GDPR program and an AI Act program and a NIST program in parallel.

**Operating rule:** where two frameworks cover the same ground, the stricter requirement governs and becomes the control.

*Statutory references point to provisions, not to legal conclusions. Scope and effective dates must be verified against current law before external use.* <!-- TODO: verification pass with outside counsel -->

---

## Legend

| Column | Meaning |
|---|---|
| Control | Athena Pay's internal control ID and name |
| Applies to | Which of the five systems the control binds |
| EU AI Act | Provision driving the requirement |
| GDPR | Provision driving the requirement |
| NIST AI RMF | Function: GOVERN / MAP / MEASURE / MANAGE |
| ISO/IEC 42001 | Clause or Annex A control family |
| US state | Colorado AI Act (SB24-205) · NYC Local Law 144 |
| Evidence | The artifact or record that proves the control operates |

---

## A. Govern — accountability and oversight

| Control | Applies to | EU AI Act | GDPR | NIST AI RMF | ISO 42001 | US state | Evidence |
|---|---|---|---|---|---|---|---|
| **AG-01** Named owner per AI system, with business/technical split and one A per decision | All 5 | Art. 26 (deployer obligations) | Art. 24 (controller accountability) | GOVERN 2 | Cl. 5.3 roles | CO: duty of care | [RACI matrix](../artifacts/08-raci-matrix.md), [AI inventory](../artifacts/02-ai-inventory.md) |
| **AG-02** AI Governance Council with documented decision rights, quorum, and decision log | All 5 | Art. 26 | Art. 24 | GOVERN 1, 2 | Cl. 5.1, 9.3 | — | [Council terms of reference](../artifacts/09-council-terms-of-reference.md) |
| **AG-03** AI acceptable use policy, acknowledged by all staff | All 5 | Art. 4 (AI literacy) | Art. 32 | GOVERN 3, 4 | Cl. 7.2, A.2 | — | [Acceptable use policy](../artifacts/04-acceptable-use-policy.md) |
| **AG-04** AI procurement gate — no AI tool without intake and review | CopyGen, CVScreen, FraudScore | Art. 25 (value chain) | Art. 28 (processors) | GOVERN 6 | A.10 supplier | — | <!-- TODO --> |
| **AG-05** Quarterly inventory review and shadow-IT discovery sweep | All 5 | Art. 26 | Art. 30 (records) | GOVERN 1, MAP 1 | Cl. 9.1 | — | [AI inventory](../artifacts/02-ai-inventory.md) |

## B. Map — classification and documentation

| Control | Applies to | EU AI Act | GDPR | NIST AI RMF | ISO 42001 | US state | Evidence |
|---|---|---|---|---|---|---|---|
| **AM-01** Risk classification at intake and on material change, by the documented seven-step method | All 5 | Art. 6 + Annex III | — | MAP 1, 2 | Cl. 6.1, A.5 | CO: high-risk determination | [Risk map](../artifacts/01-risk-map.md) §1 |
| **AM-02** Model card per system, reviewed annually | All 5 | Art. 11 + Annex IV (technical documentation) | Art. 30 | MAP 2, 3 | A.6 | CO: impact assessment input | [CreditDecision model card](../artifacts/02-model-card-creditdecision.md) |
| **AM-03** Data provenance and purpose record for training and inference data | CreditDecision, SupportBot | Art. 10 (data governance) | Art. 5(1)(b), Art. 6 | MAP 2 | A.7 | — | <!-- TODO --> |
| **AM-04** DPIA where profiling or automated decisions are involved | CreditDecision, CVScreen, FraudScore | Art. 27 (FRIA, where applicable) | Art. 35 | MAP 1, 5 | Cl. 6.1 | CO: impact assessment | <!-- TODO --> |

## C. Measure — testing, bias, and monitoring

| Control | Applies to | EU AI Act | GDPR | NIST AI RMF | ISO 42001 | US state | Evidence |
|---|---|---|---|---|---|---|---|
| **AT-01** Pre-deployment accuracy and robustness testing against defined thresholds | All 5 | Art. 15 | — | MEASURE 2 | A.6.2 | — | <!-- TODO --> |
| **AT-02** Bias and disparate-impact testing, by protected characteristic proxy, at least annually | CreditDecision, CVScreen | Art. 10(2)(f), Art. 15 | Art. 5(1)(a) fairness | MEASURE 2.11 | A.6.2 | **NYC LL144: independent annual bias audit, published** · CO: algorithmic discrimination | <!-- TODO --> |
| **AT-03** Output validation for generative systems (structure, claims, prohibited content) | SupportBot, CopyGen | Art. 50 | — | MEASURE 2, MANAGE 2 | A.6.2 | — | [GenAI controls](../artifacts/05-genai-controls-supportbot.md) |
| **AT-04** Input scanning for PII before third-party transmission | SupportBot, CopyGen | — | Art. 5(1)(c), Art. 32 | MEASURE 2, MANAGE 2 | A.7 | — | [GenAI controls](../artifacts/05-genai-controls-supportbot.md) |
| **AT-05** Audit logging with defined retention, sufficient to reconstruct a decision | All 5 | Art. 12 (record-keeping), Art. 19 | Art. 5(2), Art. 30 | MEASURE 1, MANAGE 4 | A.6.2, A.9 | CO: record retention | <!-- TODO --> |
| **AT-06** Drift and performance monitoring with alert thresholds | CreditDecision, FraudScore | Art. 72 (post-market monitoring) | — | MEASURE 2, MANAGE 4 | Cl. 9.1 | — | <!-- TODO --> |
| **AT-07** Cost ceiling and spend alert for metered AI services | SupportBot, CopyGen | — | — | MANAGE 1 | Cl. 8.1 | — | [GenAI controls](../artifacts/05-genai-controls-supportbot.md) |

## D. Manage — transparency, human oversight, and response

| Control | Applies to | EU AI Act | GDPR | NIST AI RMF | ISO 42001 | US state | Evidence |
|---|---|---|---|---|---|---|---|
| **AN-01** Disclosure that the user is interacting with AI | SupportBot | **Art. 50(1)** | Art. 13, 14 | MANAGE 4 | A.8 | CO: consumer disclosure | [GenAI controls](../artifacts/05-genai-controls-supportbot.md) |
| **AN-02** Disclosure to candidates that AI is used in screening | CVScreen | Art. 26(7) | Art. 13, 14, **Art. 22(3)** | MANAGE 4 | A.8 | **NYC LL144: 10 business days' notice** | <!-- TODO --> |
| **AN-03** Meaningful human review of adverse automated decisions, with authority to overturn | CreditDecision, CVScreen | Art. 14 (human oversight) | **Art. 22** | MANAGE 2 | A.9 | CO: right to appeal | <!-- TODO --> |
| **AN-04** Explanation and adverse action notice to the affected person | CreditDecision | Art. 86 (right to explanation) | Art. 15, 22(3) | MANAGE 4 | A.8 | ECOA / FCRA adverse action; CO: statement of reasons | <!-- TODO --> |
| **AN-05** AI incident response runbook, tested by tabletop | All 5 | Art. 73 (serious incident reporting) | Art. 33, 34 (breach notification) | MANAGE 4 | Cl. 10, A.9 | CO: AG notification of discrimination | [Incident runbook](../artifacts/04-incident-runbook.md) |
| **AN-06** Vendor due diligence: audit rights, model documentation, subprocessors | FraudScore, CVScreen, CopyGen | Art. 25 | **Art. 28** | GOVERN 6, MAP 4 | A.10 | — | [FraudScore assessment](../artifacts/03-risk-assessment-fraudscore.md) |
| **AN-07** Cross-border transfer mechanism: current SCCs plus Transfer Impact Assessment | CreditDecision, FraudScore, SupportBot, CVScreen | — | **Ch. V (Art. 44–49)** | GOVERN 6, MAP 4 | A.7 | — | [FraudScore assessment](../artifacts/03-risk-assessment-fraudscore.md) |
| **AN-08** Decommission and rollback path per system | All 5 | Art. 20 | Art. 17 | MANAGE 2 | Cl. 8.1 | — | <!-- TODO --> |

---

## Coverage check

Which controls each system needs, and where the gap sits on Day 1.

| System | Controls in scope | Implemented Day 1 | Gap |
|---|---|---|---|
| CreditDecision | AG-01, AM-01→04, AT-01, AT-02, AT-05, AT-06, AN-03, AN-04, AN-07, AN-08 | AN-03 partial (appeals queue only) | <!-- TODO: count --> |
| FraudScore | AG-01, AG-04, AM-01, AM-02, AT-01, AT-05, AT-06, AN-05, AN-06, AN-07, AN-08 | None | <!-- TODO --> |
| SupportBot | AG-01, AM-01→03, AT-03, AT-04, AT-05, AT-07, AN-01, AN-05, AN-07 | AT-03 partial (profanity filter only) | <!-- TODO --> |
| CVScreen | AG-01, AG-04, AM-01, AM-02, AM-04, AT-02, AT-05, AN-02, AN-03, AN-06, AN-07 | None | <!-- TODO --> |
| CopyGen | AG-01, AG-03, AG-04, AM-01, AT-03, AT-04, AT-07, AN-06 | None | <!-- TODO --> |
