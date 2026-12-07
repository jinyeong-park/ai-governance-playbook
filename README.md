# AI Governance Program — Athena Pay

> A 90-day AI governance program for a 540-person US/EU consumer fintech running five AI systems in production — inventory, risk classification, model cards, policy, GenAI controls, and a scorecard.

*Athena Pay is a fictional company. Case facts are adapted from an AI governance course case brief; vendor names have been changed. The risk classifications, controls, decisions, and artifacts in this repo are my own work. Nothing here is legal advice.*

[![governance checks](https://github.com/jinyeong-park/ai-governance-playbook/actions/workflows/governance-checks.yml/badge.svg)](https://github.com/jinyeong-park/ai-governance-playbook/actions/workflows/governance-checks.yml)

![EU AI Act](https://img.shields.io/badge/EU%20AI%20Act-Annex%20III-003399.svg)
![GDPR](https://img.shields.io/badge/GDPR-Art.%2022%20%C2%B7%20Ch.%20V-003399.svg)
![NIST AI RMF](https://img.shields.io/badge/NIST%20AI%20RMF-1.0-005ea2.svg)
![ISO 42001](https://img.shields.io/badge/ISO%2FIEC-42001-444444.svg)
![Colorado AI Act](https://img.shields.io/badge/Colorado-SB24--205-8a1538.svg)
![NYC LL144](https://img.shields.io/badge/NYC-Local%20Law%20144-8a1538.svg)

---

## The problem

Most AI governance programs fail the same way: a policy PDF nobody reads, an inventory that is out of date the week it is published, and no owner at the moment a system actually ships. Athena Pay has the sharper version of that problem — five AI systems in production, three of them high-risk, zero model cards, zero risk classifications, and live complaints in two jurisdictions.

This repo is the program I would run: an operating model with owners, gates, and measurable coverage — not a template pack.

---

## The brief in 60 seconds

| | |
|---|---|
| **Company** | Athena Pay, Inc. — consumer fintech (mobile banking, instant credit, P2P payments) |
| **Scale** | 540 employees (220 two years ago) · USD 142M revenue · USD 1.1B valuation |
| **Customers** | 3.1M in the US (50 states) · 800K in the EU (14 member states, served from Dublin) |
| **Structure** | Delaware C-corp (SF) + Athena Pay (Ireland) Ltd, Dublin + Athena Pay (UK) Ltd, London |
| **Licences** | State money transmitter (49 states) + FDIC partner bank · PSD2 payment institution (CBI) · FCA authorised |
| **Regulators** | CFPB, OCC, NYDFS · Central Bank of Ireland · FCA |
| **AI systems** | 5 in production — 3 HIGH risk, 1 LIMITED, 1 MINIMAL (shadow IT) |
| **Governance today** | 0 model cards · 0 risk classifications · 0 assigned system owners · no AI inventory |
| **Live exposure** | 3× GDPR Art. 22 requests · 2× EEOC complaints · 2× CFPB complaints · chatbot promised a USD 50,000 loan it could not deliver |
| **Trigger** | New CEO from bank compliance; Series C investors flagged AI governance as a material due-diligence gap |
| **Mandate** | 90 days. No team. No budget allocated. Reports to the CCO, dotted line to the EU Managing Director. |

---

## The five AI systems

| # | System | What it does | Built / bought | Volume | EU AI Act tier | Primary legal hook | Owner today |
|---|---|---|---|---|---|---|---|
| 1 | **CreditDecision** | Instant credit decisioning up to USD 5,000 / EUR 4,500 | Built in-house (2022), gradient-boosted trees | ~8,000 decisions/day | **HIGH** | Annex III 5(b) · ECOA · FCRA · CFPB adverse action | None (de facto: lead data scientist) |
| 2 | **FraudScore** | Real-time transaction fraud scoring | Bought (vendor, US) | ~4M transactions/day | **HIGH** | Annex III 5(c) · GDPR Ch. V — EU→US transfer with no SCCs or TIA | Head of Engineering, Payments |
| 3 | **SupportBot** | First-line customer service chatbot (GenAI) | Built on a third-party LLM API | ~15,000 conversations/day (60% of inbound) | **LIMITED** | AI Act Art. 50 disclosure · UDAAP (regulated financial promise) | Head of Product (on paper) |
| 4 | **CVScreen** | Ranks engineering CVs, produces a "fit score" | Bought (third-party API) | ~200 CVs/month | **HIGH** | Annex III 4(a) · GDPR Art. 22 · NYC LL144 bias audit · EEOC | None (People team, informal) |
| 5 | **CopyGen** | Marketing copy — subject lines, push, social | Shadow IT (consumer plans, personal cards) | 11 marketers, daily | **MINIMAL** | TILA advertising · EU consumer credit advertising | Nominal (Head of Marketing) |

A sixth system is pending confirmation — an internally hosted LLM for code review, surfaced by the engineering survey with no procurement record. The count of five is not yet credible: see [02-ai-inventory.md](artifacts/02-ai-inventory.md) §2.

Tiers follow the seven-step method in [01-risk-map.md](artifacts/01-risk-map.md), not judgement. Full detail: [reference/company-brief.md](reference/company-brief.md)

---

## The governance gate

```mermaid
flowchart LR
  A[New or discovered AI use case] --> B[Intake form]
  B --> C[Risk classification]
  C -->|Minimal| D[Register + acceptable use policy]
  C -->|Limited| E[Disclosure + logging + eval thresholds]
  C -->|High| F[Full assessment:<br/>bias, privacy, vendor, transfer]
  F --> G{AI Governance Council}
  G -->|Approve| H[Deploy with controls + monitoring]
  G -->|Approve with conditions| F
  G -->|Decline| I[Documented decline + alternative]
  D --> J[Quarterly inventory review]
  E --> J
  H --> J
```

---

## The six pillars

The program is organised around six questions. They are not a flat list — they stack, and each layer makes the next one possible.

| # | Pillar | The question | What it looks like when it fails in public |
|---|---|---|---|
| 01 | **Accountability** | Who owns it? | Apple Card, 2019 — facing bias allegations, neither Apple nor Goldman Sachs could say publicly who owned the credit-decision model |
| 02 | **Risk management** | What can go wrong? | Zillow Offers, 2021 — pricing models drifted from a fast-moving market; losses exceeded USD 500 million and the business was shut down |
| 03 | **Transparency** | Can you explain it? | Dutch childcare benefits — an opaque fraud-detection algorithm wrongly accused thousands of families and brought down the cabinet in 2021 |
| 04 | **Fairness** | Who benefits or is harmed? | Amazon, 2018 — a recruiting tool penalised CVs containing "women's", learned from a decade of male-dominated hiring |
| 05 | **Privacy** | Whose data is protected? | Samsung, 2023 — engineers pasted confidential source code into ChatGPT, triggering a company-wide ban on third-party LLMs |
| 06 | **Compliance** | What law applies? | Italy's DPA temporarily banned ChatGPT in 2023 over GDPR, costing weeks of access to a major European market |

```
06  COMPLIANCE                              the legal floor; wraps everything below
03/04/05  TRANSPARENCY · FAIRNESS · PRIVACY  the outcomes governance owes people
02  RISK MANAGEMENT                          the engine; continuous, never one-and-done
01  ACCOUNTABILITY                           the foundation; without named owners nothing above holds
```

Accountability comes first because a risk register with no owner is a list, and a monitoring threshold with no owner alerts nobody. **Exposure for getting this wrong:** EU AI Act fines reach EUR 35 million or 7% of global turnover; GDPR reaches 4%.

## Repo map

| File | What it is | Who uses it | Status |
|---|---|---|---|
| [reference/company-brief.md](reference/company-brief.md) | Canonical fact sheet — the figures every assessment cites | Everyone | Draft |
| [reference/framework-crosswalk.md](reference/framework-crosswalk.md) | Control × EU AI Act × GDPR × NIST AI RMF × ISO 42001 × Colorado × NYC LL144 | Compliance, counsel, auditors | Draft |
| [artifacts/01-risk-map.md](artifacts/01-risk-map.md) | One-page risk map: 5 systems into AI Act tiers, with US framework parallels | Board, exec | Draft |
| [artifacts/02-ai-inventory.md](artifacts/02-ai-inventory.md) | AI system register — owner, data, model, jurisdiction, tier | Governance Council | Draft |
| [artifacts/02-model-card-creditdecision.md](artifacts/02-model-card-creditdecision.md) | Model card for the highest-risk system | Data science, compliance, regulators | Draft |
| [artifacts/03-risk-assessment-fraudscore.md](artifacts/03-risk-assessment-fraudscore.md) | Vendor risk assessment — bias, privacy, vendor, cross-border transfer | Procurement, legal | Draft |
| [artifacts/04-acceptable-use-policy.md](artifacts/04-acceptable-use-policy.md) | AI acceptable use policy that holds in both US and EU | All employees | Draft |
| [artifacts/04-incident-runbook.md](artifacts/04-incident-runbook.md) | AI incident response runbook + the SupportBot tabletop | On-call, comms, compliance | Draft |
| [artifacts/05-genai-controls-supportbot.md](artifacts/05-genai-controls-supportbot.md) | GenAI control set — prompt scanning, output validation, cost ceiling, disclosure | Product, engineering | Draft |
| [artifacts/06-90-day-roadmap.md](artifacts/06-90-day-roadmap.md) | 30 / 60 / 90 plan + stakeholder buy-in plan | CEO, CCO, EU MD | Draft |
| [artifacts/07-governance-scorecard.md](artifacts/07-governance-scorecard.md) | 5 systems × 6 pillars, with sequenced remediation | Board | Draft |
| [artifacts/08-raci-matrix.md](artifacts/08-raci-matrix.md) | Decision rights — seven decisions, one named owner each | System owners, exec | Draft |
| [artifacts/09-council-terms-of-reference.md](artifacts/09-council-terms-of-reference.md) | Governance Council: membership, decision rights, quorum, decision log | Exec, board | Draft |
| [schema/system.schema.json](schema/system.schema.json) | The AI system record, as a schema | Anything that reads the data | Working |
| [data/systems/](data/systems) | Six system records — **the source of truth** | Everything else | Working |
| [rules/frameworks.yaml](rules/frameworks.yaml) | Framework registry — every law and standard, its scope, authority, and when it was last verified | The checker, a future agent | Working |
| [rules/classification.yaml](rules/classification.yaml) | EU AI Act classification as executable rules | The checker, a future agent | Working |
| [rules/controls.yaml](rules/controls.yaml) | 24 controls with machine-evaluable applicability | The checker, a future agent | Working |
| [evals/gold/classification.yaml](evals/gold/classification.yaml) | Gold set — 5 labelled classification cases | Measuring any classifier | Working |
| [rules/CHANGELOG.md](rules/CHANGELOG.md) | What changed in the rules, when, and verified by whom | Auditors | Working |
| [decisions.log.yaml](decisions.log.yaml) | Append-only log of decisions, rationale, and dissent | Auditors, the next governance lead | Working |
| [data/derived-snapshot.yaml](data/derived-snapshot.yaml) | Frozen baseline of every derived tier and obligation set | `--impact` diffs against it | Working |
| [scripts/check.py](scripts/check.py) | Validates the data, re-derives every tier, runs the gold set, checks the docs still agree | CI, pre-commit | Working |
| [scripts/intake.py](scripts/intake.py) | Registers a new system: asks for facts, derives the tier, prints its obligations | Anyone adding an AI system | Working |
| [scripts/links.py](scripts/links.py) | Checks every internal citation resolves, file and heading anchor | CI | Working |
| [.github/workflows/governance-checks.yml](.github/workflows/governance-checks.yml) | Runs all of the above on every pull request | CI | Working |
| [requirements.txt](requirements.txt) | Pinned dependencies, so a passing check reproduces | Anyone running the checks | Working |

---

## The data layer

The markdown above is what a person reads. The records under `data/` are what the program actually runs on, because prose cannot be queried, validated, or evaluated — and this playbook is the foundation for an agentic version of the same program.

The split that makes that defensible:

```
LLM        →  extract facts from a system description into a system record
rules      →  decide the tier, deterministically and reproducibly
LLM        →  write the reasoning in prose
human      →  promote the record from proposed to approved
```

A model asked to classify a system guesses a tier. The rules do not, and the gold set proves it:

| Case | System | Expected | What it tests |
|---|---|---|---|
| gold-001 | CreditDecision | high · Annex III 5(b) | Baseline Annex III match |
| gold-002 | FraudScore | high · Annex III 5(c) | 5(c) vs 5(b) — "fintech ⇒ 5(b)" fails here |
| **gold-003** | **SupportBot** | **limited · Art. 50(1), score 16** | **Scores 16, which the grid calls High. Step 4 found no Annex III match, so the tier holds and the controls move instead. An LLM says High.** |
| gold-004 | CVScreen | high · Annex III 4(a) | Multi-jurisdiction obligations (US, EU, UK, NY) |
| gold-005 | CopyGen | minimal · score 6 | Tier is not priority — still four remediation items |
| gold-006 | *inline* | **unacceptable · Art. 5** | Workplace emotion recognition. The answer that must never come back "undetermined" |
| gold-007 | *inline* | unacceptable · Art. 5 | Social scoring. Step 3 must win before step 4 is consulted |
| gold-008 | *inline* | high · Annex III 5(a) | Essential public services, distinguished from the 5(b)/5(c) cases |
| gold-009 | *inline* | **null** | Abstention. No rule fires, no score — the answer is *no tier*, not "minimal" |

```bash
python3 scripts/intake.py                      # register a new system -> tier + its obligation checklist
python3 scripts/check.py                       # validate, re-derive every tier, run the gold set
python3 scripts/check.py --obligations AI-004  # every control and provision that binds one system
python3 scripts/check.py --reach nyc_ll144     # which systems a given law actually reaches
python3 scripts/check.py --snapshot            # freeze today's derivation as the baseline
python3 scripts/check.py --impact              # after a rules change: what moved, and what needs re-review
python3 scripts/check.py --verify-snapshot     # CI: is the committed baseline still what the rules derive?
python3 scripts/links.py                       # every internal citation still resolves
```

The checker re-derives each tier from the rules with the recorded classification hidden, so the data and the rules cannot drift apart silently. It also checks that the markdown still agrees with the data — it has already caught one citation imprecision (`Art. 50` where `Art. 50(1)` was meant). Current state: 6 records, 6 tiers reproduced, 9/9 gold cases passing, 0 inconsistencies.

These run as a gate, not a convenience. [`governance-checks.yml`](.github/workflows/governance-checks.yml) runs them on every pull request, and `--verify-snapshot` fails the build if `data/derived-snapshot.yaml` no longer matches what the rules currently derive — otherwise a rules edit could leave `--impact` comparing against a stale world and report that nothing moved. It compares the derivations and ignores the baseline's own date, because a baseline is a claim about what the rules produce, not about the day someone wrote it down. The one standing warning is that the eight frameworks have never been verified against a primary source; that is disclosed rather than suppressed, and it does not fail the build until the verification pass is done.

Two design notes worth stating. `applies_when` predicates mean registering a system *produces* its obligation list instead of someone remembering to look it up — a hardcoded list of system names rots the moment a sixth system appears. And every record carries `status: proposed | reviewed | approved`: a governance agent may propose, only a human approves. A governance system that self-approves is a contradiction.

### Registering a new system

The playbook is not a checklist you read against a system you already built. For the markdown artefacts that is true — they are Athena Pay's worked decisions, there to show how the reasoning goes. But the data layer runs on any system, and [`scripts/intake.py`](scripts/intake.py) is the way in:

```bash
python3 scripts/intake.py                       # interactive
python3 scripts/intake.py --questions           # the question set, for an LLM to fill
python3 scripts/intake.py --answers facts.yaml  # non-interactive
```

It asks for facts and nothing else. **There is no question that asks what the risk tier is**, because that is the rules' job — so you cannot argue a system into a lower tier here, and you cannot score it into a higher one. Step 5 is offered only when no rule settled the tier, which is the single situation the method permits it. Supplying severity 5 × likelihood 5 on an Art. 50(1) system leaves it `limited`; supplying 1 × 1 on an Annex III 5(c) system leaves it `high`.

What comes back is the tier, its citation, how it was derived, and the unchecked obligation list for that system — except for an Art. 5 prohibition, where no checklist is produced at all. There is no control set that makes a prohibited system lawful, and printing boxes to tick would read as a compliance pathway.

The record it writes is `status: proposed`, both for the record and for the classification. A human promotes it.

**The question set is derived from the rules, not hardcoded.** Intake parses every predicate in `rules/classification.yaml` and `rules/controls.yaml` and asks for the facts they actually reference, so adding an Annex III category whose test needs a new fact makes intake start asking for it. If a predicate references a fact intake has no question for, it refuses to run rather than writing a record with a silent hole in it. Facts the schema allows but no rule reads are asked separately and labelled as not currently rule-bearing — which is a useful signal in itself.

`--questions` and `--answers` are the agent boundary: an LLM reads the questions, extracts the facts from a system description, and writes the answers file; the rules do the rest and the LLM never picks the tier. That keeps the repo deterministic and testable while making the LLM's job a documented file format rather than a prompt.

Building this surfaced three defects, which is the recurring argument for executable rules over prose. All seven Art. 5 prohibition rules and two Annex III rules were **unreachable** — they tested for `use_case` values the schema forbade, so a system registered for workplace emotion recognition would have classified as *undetermined* rather than *prohibited*. AT-02 (bias testing) was keyed to two use cases instead of to the tier, silently exempting the high-risk fraud model while [`artifacts/03-risk-assessment-fraudscore.md`](artifacts/03-risk-assessment-fraudscore.md) assigned AT-02 as its mitigation. And `in_state('NY')` hid its dependency on `us_states`, so LL144's applicability was never asked about. All three are fixed, all three now have a check or a gold case behind them, and all three are in [`rules/CHANGELOG.md`](rules/CHANGELOG.md).

### When the law changes

Regulatory change is the normal case, not an exception, so it is a workflow rather than a rewrite. Frameworks live in a registry with their own scope, authority, and `last_verified` date; a framework reaches a system only when both its territory and its subject matter apply, which is why NYC LL144 reaches the CV screener and not the credit model. Each classification records the rules version it was `derived_under`.

```
verify against a primary source  ->  edit the rule  ->  bump the version
   ->  --impact names the systems whose tier or obligations moved
   ->  human re-approves each one  ->  --snapshot sets the new baseline
```

A tier mismatch is read differently depending on who signed it: on a `proposed` record it is a data defect and fails the check, on an `approved` one it is a re-review queue. Those are different events and a single red X for both is useless.

Dry run of an amendment adding a new Annex III category for customer-facing financial assistants:

```
CHANGED   AI-003 SupportBot
          tier limited -> high
          basis Art. 50(1) -> Annex III, point 5(d)
          obligations added: AM-04, AT-06
```

That is the shape a regulatory-watch agent would drive later: it proposes the rules diff, `--impact` computes the blast radius, a human approves the reclassification, and `rules/CHANGELOG.md` keeps the audit trail. Without the registry and the versions there is nothing to diff against, which is why they go in now rather than after the agent exists.

<!-- TODO: the governance agent, once it exists, is itself an AI system and belongs in data/systems/ as AI-007. -->

## Maturity: baseline → target

Six pillars, scored Nonexistent → Ad-hoc → Defined → Measured → Optimised.

| Pillar | Day 1 | Day 90 target | Evidence that proves it |
|---|---|---|---|
| Accountability | Nonexistent — no owners assigned; "whoever built it" | Defined | [RACI per system](artifacts/08-raci-matrix.md) with one named A per decision; Council with documented decision rights |
| Risk management | Nonexistent — risk is discovered when something breaks | Measured | Risk register with residual ratings; pre-launch gate with an SLA |
| Transparency | Nonexistent — zero model cards, no inventory | Measured | Model cards for all 5; inventory reviewed quarterly |
| Fairness | Ad-hoc — no bias testing; vendor claims unverified | Defined | Independent bias audit commissioned for CVScreen; disparity metrics defined for CreditDecision |
| Privacy | Ad-hoc — PII to third parties unscanned; EU→US transfers without current SCCs/TIA | Defined | Refreshed SCCs + TIA; input scanning on GenAI; retention set for audit |
| Compliance | Ad-hoc — exposure unquantified in both jurisdictions | Measured | Dual-jurisdiction exposure quantified for the board; regulator notification process documented |

Scoring detail: [artifacts/07-governance-scorecard.md](artifacts/07-governance-scorecard.md)

---

## Three hard calls

The judgment, not the templates. Each is written up with the reasoning, the cost, and what I traded away.

1. **SupportBot is LIMITED risk but gets high-risk-equivalent controls.** It scores 16 on severity × likelihood, which the scoring grid would call High — but no Annex III category matches, so the tier holds and the *controls* change instead. Classification tracks the law; controls track exposure. Collapsing the two makes both negotiable. → [05-genai-controls-supportbot.md](artifacts/05-genai-controls-supportbot.md)
2. **FraudScore goes first, before CreditDecision.** CreditDecision is the bigger model risk, but FraudScore carries a live GDPR Chapter V problem on an auto-renewing contract. Sequencing follows legal exposure and contract dates, not model complexity. → [03-risk-assessment-fraudscore.md](artifacts/03-risk-assessment-fraudscore.md)
3. **CVScreen: pause the tool, or commission the bias audit and keep running?** Four hiring managers, 200 CVs a month, a bias audit obligation already in arrears, and two complaints filed. → [01-risk-map.md](artifacts/01-risk-map.md)

---

## How the program is measured

Governance that cannot be measured cannot be defended to a board.

| Metric | Definition | Day 1 | Day 90 target |
|---|---|---|---|
| Inventory coverage | AI systems in the register ÷ AI systems known to exist | — | 100% of known, with a discovery process for the rest |
| High-risk documentation | High-risk systems with a current model card | 0 / 3 | 3 / 3 |
| Owner assignment | Systems with a named, acknowledged owner | 0 / 5 | 5 / 5 |
| Time to review | Median days from intake to gate decision | n/a | ≤ 10 working days |
| Overdue high risks | Open high-severity register items past their remediation date | — | 0 |
| Shadow IT | AI tools discovered outside procurement, and closed or brought in | — | Tracked monthly |
| GenAI cost control | Systems with a spend ceiling and an alert | 0 / 2 | 2 / 2 |

---

## Limitations

- Athena Pay is fictional; its figures come from a case brief, not from a client engagement. Vendor names are fictional.
- Not legal advice. Statutory references point to provisions, and the applicable obligations and effective dates should be verified against current law before being relied on.
- The case brief's own regulatory dates are treated as given. Day 1 is the brief's T0, not today's date.
- Single-author work. In a real program, legal, data science, and the system owners would each sign their own sections.

---

## About

Built by Jenny Park — product and growth background (SAP, AdTech, Meta Ads), now working on AI governance. I build AI systems, which is most of why I care how they are governed.

[LinkedIn](https://www.linkedin.com/in/jennypark7) · [GitHub](https://github.com/jinyeong-park) · [jynlab.com](https://jynlab.com)
