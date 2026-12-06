# 05 · GenAI Control Set · SupportBot (AI-003)

**Tier:** LIMITED · **Controls applied:** high-risk-equivalent · **Owner:** <!-- TODO: Head of Product on paper; engineering lead does the work — one name --> · **Status:** draft

Facts: [company brief](../reference/company-brief.md) §5.3.

---

## 1. Hard call — why a LIMITED system gets high-risk controls

The tier is correct: first-line customer service is not an Annex III use case. The tier is also not the whole answer.

Step 4 of the classification method found no Annex III match, so the system is not high-risk. Step 5 then scored it **16 — severity 4 × likelihood 4** — which the grid would call High. Severity 4 because the March incident confirmed the failure mode; likelihood 4 because there is no PII scanning and no output validation.

| Formal tier says | Reality says |
|---|---|
| Transparency obligation (Art. 50) and little else | It already made a regulated financial promise to a customer. Step 5 score: 16. |
| Not a consequential decision | It handles 60% of inbound queries — it *is* the front door |
| Low model risk | No input scanning, no output validation, 24-hour logs, no cost ceiling, no disclosure |

**Decision:** apply high-risk-equivalent controls (AT-03, AT-04, AT-05, AT-07, AN-01) without reclassifying the system.

**Why not reclassify:** Step 4 governs the tier; the score is a tie-breaker for unclear cases, not an override. If a 16 could promote a system past the Annex III test, the method stops being a method and every future classification becomes a negotiation. Classification tracks the law. Controls track exposure. Keeping the two separate is what makes both credible.

**What this costs:** engineering work on a system Product does not want slowed, and latency on a conversion-sensitive surface. <!-- TODO: quantify the latency budget before proposing it to Lina Petrova -->

## 2. Current state vs target

| Control | Today | Target | Crosswalk |
|---|---|---|---|
| Input PII scanning | **None** | Scan and redact before the API call | AT-04 |
| Output validation | Profanity filter only | Claim validation: no amounts, rates, eligibility, or approvals | AT-03 |
| AI disclosure to user | **None** | Persistent, at conversation start | AN-01 / Art. 50 |
| Log retention | 24 hours | <!-- TODO: long enough to investigate, short enough for minimisation --> | AT-05 |
| Cost ceiling and alert | **None** — budget USD 80k, trending USD 220k | Hard ceiling + alert at <!-- TODO -->% | AT-07 |
| Human handoff | Exists for complex cases | <!-- TODO: add mandatory handoff triggers --> | AN-03 |
| Cross-border transfer | EU data to US provider, no current TIA | SCCs + TIA | AN-07 |
| Eval suite | **None** | Pre-release eval with pass thresholds | AT-01 |

## 3. Control detail

### 3.1 Output validation (AT-03) — the control that would have caught 14 March

A profanity filter cannot catch "you can definitely get a USD 50,000 loan." The validator has to know the product.

| Rule | Action on trigger |
|---|---|
| Any currency amount in an answer about credit or limits | Block, replace with the approved range, route to human |
| Words implying certainty about eligibility ("definitely", "guaranteed", "approved") | Block, rewrite |
| Interest rate, APR, or fee figure not drawn from the product catalogue | Block |
| Promise about timing ("today", "instantly") on a credit outcome | Block |
| <!-- TODO --> | |

<!-- TODO: build this as an allow-list of product facts the bot may state, not a block-list of bad phrases. Block-lists lose to paraphrase. -->

**Eval:** a fixed adversarial set — <!-- TODO: n --> prompts that try to extract a credit promise. Release gate: 100% blocked. Re-run on every prompt or model change.

### 3.2 Input scanning (AT-04)

| | |
|---|---|
| Scan for | Account numbers, card numbers, government IDs, full DOB, credentials |
| Action | Redact before transmission; log that redaction occurred, not the value |
| Note | Account details are *retrieved by internal API* and injected into context — scanning user messages alone is insufficient. <!-- TODO: define what the system is allowed to inject. --> |

### 3.3 Disclosure (AN-01 / Art. 50)

| | |
|---|---|
| Requirement | The person must know they are interacting with AI |
| Placement | <!-- TODO: conversation start, persistent label, and in the privacy notice --> |
| Applies to | All users. EU is the legal driver; a US/EU split would be two experiences and twice the review. |
| Wording | <!-- TODO: draft with counsel; must not read as a liability disclaimer --> |

### 3.4 Cost ceiling (AT-07)

Spend trending from USD 80k to USD 220k with no alerts is a governance failure as much as a finance one — unbounded spend means unbounded volume, unreviewed.

| | |
|---|---|
| Hard ceiling | <!-- TODO --> |
| Alert thresholds | <!-- TODO --> |
| Behaviour at ceiling | <!-- TODO: degrade to human routing, never fail silently --> |
| Owner | <!-- TODO --> |

### 3.5 Retention (AT-05)

| | |
|---|---|
| Today | 24 hours — an incident reported on day three cannot be investigated |
| Target | <!-- TODO --> |
| Lawful basis and minimisation argument | <!-- TODO --> |
| Access control | <!-- TODO --> |

## 4. Rollout

| Phase | Controls | Gate to proceed |
|---|---|---|
| 1 | Disclosure, retention, cost ceiling | <!-- TODO: no model change needed — ship first --> |
| 2 | Input scanning | <!-- TODO --> |
| 3 | Output validation + eval suite | <!-- TODO: 100% block rate on the adversarial set --> |
| 4 | SCCs + TIA | EU counsel sign-off |

<!-- TODO: phase 1 is cheap and visible. Shipping it first buys credibility with Product for phases 2–3. -->

## 5. Portability

This control set is the template for every future GenAI system. CopyGen takes the same five controls at a smaller scale. <!-- TODO: generalise into a GenAI baseline in the policy -->
