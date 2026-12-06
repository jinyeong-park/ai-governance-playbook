# 09 · AI Governance Council · Terms of Reference

**Convened:** Day 61–90 · **Chair:** Chief Compliance Officer · **Secretariat:** AI Governance Lead · **Status:** draft

Without a Council, AI governance is a set of good intentions owned by nobody. With one, it is a set of enforceable decisions owned by named people.

Facts: [company brief](../reference/company-brief.md).

---

## 1. What the Council fixes

| Failure without a Council | How it shows up at Athena Pay |
|---|---|
| Decisions fall through gaps | Risk, Legal, and Engineering each assumed someone else approved the deployment. Nobody did — five systems in production, none formally approved. |
| Frameworks stay on paper | A policy nobody reads and nobody enforces is not governance. |
| Incidents have no clear owner | The SupportBot screenshot reached the CEO before anyone internally knew. Nobody had authority to pull the system. |

One body. Named members. Documented authority. Scheduled meetings. Enforceable decisions.

## 2. Membership

| Seat | Who | Why they are here |
|---|---|---|
| Executive Sponsor | Anika Sorensen, CEO | Gives the Council teeth. Decisions stick when the CEO is the escalation path. |
| **Chair** | Robert Chen, CCO | Owns regulatory exposure; primary interface to regulators. |
| Technology | Jonas Weber, CTO | Controls deployment. Nothing ships without engineering understanding the decision. |
| EU regulatory voice | Aoife O'Brien, EU Managing Director | Central Bank of Ireland scrutiny and EU AI Act readiness. Dublin is not an afterthought of a US program. |
| Secretariat | AI Governance Lead | Runs the agenda, manages follow-ups, maintains the decision log. |
| Legal Counsel | <!-- TODO: GC or outside counsel; the CDO role is vacant and recruitment is in progress --> | Flags legal exposure before it becomes a regulatory event. |
| Business Unit Lead | **Rotating seat, per agenda item** | Brings operational context. A different lead each meeting depending on the systems under review. |

<!-- TODO: the Chief Data Officer role was created two months ago and is being recruited. That hire is the likely long-term home for AI governance — write the handover into the terms of reference now rather than renegotiating later. -->

## 3. Decision rights

The single most important output of these terms of reference. **Undocumented authority is no authority.**

| The Council decides | The Council does **not** decide |
|---|---|
| Approve or reject high-risk AI deployments | Which model architecture to use |
| Set and update the AI Acceptable Use Policy | Day-to-day engineering or product choices |
| Define the risk classification methodology | Feature prioritisation or roadmap sequencing |
| Escalation and incident response authority | Vendor contract negotiations — advises only |
| Approve vendors handling sensitive AI workloads | Individual hiring decisions made using AI tools |
| Commission bias audits and independent validation | Operational monitoring — stays with system owners |
| Decide on decommissioning any AI system | |

The right-hand column matters as much as the left. A Council that drifts into architecture reviews loses the CTO, and with him the ability to make anything ship.

## 4. How it operates

| | |
|---|---|
| **Cadence** | Monthly standing meeting, 60 minutes. <!-- TODO: monthly for the first two quarters, then quarterly once Defined maturity holds --> |
| **Emergency session** | Within 48 hours if a high-risk system triggers an incident |
| **Quorum** | The Chair plus at least two other members. **No quorum, no binding decision.** |
| **Decision log** | Every decision recorded with date, attendees, rationale, **and dissenting views**. Stored with the AI inventory. |
| **Escalation** | Anything above the Council's authority goes to the CEO. Board-level items require a board paper within 5 business days. |
| **Standing papers** | Inventory delta since last meeting · open high risks past due · incidents · intake queue with time-in-queue |

**Recording dissent is not a formality.** If the CTO objects to a control and the Council proceeds, that objection is the evidence that the trade-off was made deliberately. A log of unanimous decisions is a log nobody trusts.

## 5. First agenda — Day 61–90

| # | Item | Outcome needed |
|---|---|---|
| 1 | Ratify the AI inventory | Register adopted as the system of record, including the pending AI-006 and the incomplete-count caveat |
| 2 | Adopt the risk classification methodology | The seven-step method in [01](01-risk-map.md) becomes the standard, so future classifications are not renegotiated |
| 3 | Approve the Acceptable Use Policy | [04](04-acceptable-use-policy.md) in force, with the amnesty window agreed |
| 4 | Set review dates for the three high-risk systems | CreditDecision, FraudScore, CVScreen |
| 5 | Confirm decision rights and quorum | These terms of reference signed |

<!-- TODO: items 1–4 are the Day 1–60 deliverables. The Council's first meeting ratifies work already done rather than starting it — otherwise 90 days produces a committee and no artifacts. -->

## 6. Decision log

| # | Date | Decision | Attendees | Rationale | Dissent | Review |
|---|---|---|---|---|---|---|
| D-001 | <!-- TODO --> | | | | | |

<!-- TODO: this log is the program's audit trail and the record of judgment under uncertainty. Start it at the first meeting, even if the first entry is "adopted the inventory as presented." -->
