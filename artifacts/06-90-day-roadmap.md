# 06 · 90-Day Roadmap and Stakeholder Plan

**Audience:** CEO, CCO, EU Managing Director · **Commitment:** board-level · **Status:** draft

No team, no budget, 70% of the CCO's time, and the executive team's attention for 90 days. The plan is built around what that actually buys. Facts: [company brief](../reference/company-brief.md).

---

## 1. What 90 days can and cannot deliver

| Achievable | Not achievable in 90 days |
|---|---|
| Complete inventory, every system classified | ISO 42001 certification |
| Model cards for all five systems | A finished bias audit (commissioned, not completed — <!-- TODO: typical lead time -->) |
| Policy signed off in both jurisdictions | Retrained or remediated models |
| Governance Council standing, with terms of reference | A permanent team |
| Quantified dual-jurisdiction exposure for the board | Renegotiated vendor contract (renewal date governs) |

<!-- TODO: say this to the board on Day 1. A plan that promises certification in 90 days fails in month four, and the program loses its mandate with it. -->

## 2. Days 1–30 · See it

| Deliverable | Owner | Depends on | Done when |
|---|---|---|---|
| Inventory of all AI systems, US and EU, incl. shadow-IT sweep | Me | IT, procurement, expense data, department heads | Register published; discovery process running |
| Risk classification of every system, AI Act tiers + US parallels | Me | Outside counsel review | [01-risk-map](01-risk-map.md) signed by CCO |
| First model card — CreditDecision | Me + lead data scientist | His cooperation | [02-model-card](02-model-card-creditdecision.md) reviewed by him |
| Board brief: quantified dual-jurisdiction exposure | Me + CCO | Classification, counsel | Presented; CEO can answer "do we have AI risk?" |
| Block the FraudScore auto-renewal | Me + Finance | Contract notice window | Renewal paused or notice served |

<!-- TODO: the renewal block is the one Day-30 item with an external deadline. Find the date in week one. -->

## 3. Days 31–60 · Control it

| Deliverable | Owner | Depends on | Done when |
|---|---|---|---|
| Acceptable use policy, US + EU sign-off | Me | Both legal teams, exec approval | Published and acknowledged |
| Incident response runbook | Me | CCO, comms | Published |
| Tabletop exercise — SupportBot scenario | Me | Product, Eng, Support, Comms, counsel | Run; findings written up |
| Model cards for all five systems | Me + system owners | Owners assigned in phase 1 | 5/5 |
| NYC LL144 bias audit commissioned for CVScreen | Head of People + me | Budget, independent auditor | Engagement signed |
| Owners formally assigned and acknowledged | CCO | Manager sign-off | 5/5 in the register |
| RACI workshop per system — 7 decisions, one named A each | Me + system owners | Candidates identified | [08-raci-matrix.md](08-raci-matrix.md) signed by the A on row 1 |

## 4. Days 61–90 · Run it

| Deliverable | Owner | Depends on | Done when |
|---|---|---|---|
| AI Governance Council convened, terms of reference, Dublin seat | CCO + EU MD | Exec approval | [09-council-terms-of-reference.md](09-council-terms-of-reference.md) signed; first meeting held, decision log opened |
| Audit trails enabled on high-risk systems | CTO + system owners | Engineering time | Logging live, retention set |
| First global all-hands AI training | Me + People | Policy published | Delivered; acknowledgement recorded |
| Maturity baseline documented and shared | Me | Everything above | [07-scorecard](07-governance-scorecard.md) published |
| SCCs and TIA refreshed for cross-border flows | EU counsel + me | Vendor cooperation | Executed for FraudScore, CreditDecision, SupportBot |
| GenAI controls phase 1–3 on SupportBot | Product + Eng | [05](05-genai-controls-supportbot.md) | Shipped |

## 5. Stakeholder plan

Every decision needs at least three of these people, and their interests are not aligned. This is the part of the job that is not documentation.

| Stakeholder | What they want | What they fear | My ask | What I give them |
|---|---|---|---|---|
| **Anika Sorensen** (CEO) | An answer for the board in 90 days | Being surprised again | Public backing for the gate | A board slide she can defend, and no surprises |
| **Robert Chen** (CCO) | Quantified US + EU exposure | Owning a risk he cannot size | 70% of his time, as allocated | Exposure numbers with a stated method |
| **Aoife O'Brien** (EU MD) | CBI-defensible EU readiness | Dublin treated as an afterthought of a US program | Co-sign on EU-affecting decisions | A Dublin seat on the Council, and EU-first framing where the EU rule is stricter |
| **Jonas Weber** (CTO) | Velocity | Process for its own sake | Engineering time for logging and controls | A published SLA, a same-day path for minimal-risk tools, and clear rules instead of case-by-case review |
| **Tomas Lindqvist** (Lead DS) | Recognition that CreditDecision is good work | Being told his model is unfair by someone who did not build it | Documentation and bias testing | Co-authorship of the model card — his name on it, not mine |
| **Lina Petrova** (Head of Product) | Conversion | SupportBot restricted or pulled | Output validation and disclosure | Phase-1 controls that do not touch the model, and the latency budget agreed in advance |
| **David Adler** (Head of People) | Not being the one who broke hiring law | Cost and delay of a bias audit | Candidate disclosure now, audit commissioned | I run the audit procurement; he keeps hiring moving |
| **Mira Costa** (Head of Marketing) | Her team's tools | Being blamed for shadow IT | Registration of every tool | Amnesty, and an approved toolset so her team is not worse off |
| *Vacant* (CDO) | — | — | — | A program ready to hand over, not a mess to inherit |

<!-- TODO: Tomas and Lina are the two who can stall this. Sequence them first: Tomas gets co-authorship, Lina gets phase 1. -->

## 6. Risks to the program itself

| Risk | Mitigation |
|---|---|
| Mandate decays after the board meeting | Ship a visible deliverable every two weeks |
| No budget for the bias audit | <!-- TODO: cost it and take it to the CCO in week two, not week ten --> |
| Vendor refuses to renegotiate | <!-- TODO: walk-away analysis in [03](03-risk-assessment-fraudscore.md) --> |
| CDO hire arrives mid-program and redirects it | <!-- TODO: document decisions as you go so the handover is cheap --> |
| Inventory is never complete (marketing, HR) | Discovery process, not a census — see [02](02-ai-inventory.md) |

## 7. Day 91

| | |
|---|---|
| What the board gets | <!-- TODO --> |
| What the program needs next | <!-- TODO: headcount, budget, the CDO handover --> |
| What is still open | <!-- TODO --> |
