# 02 · AI System Inventory

**Audience:** AI Governance Council · **Review cadence:** quarterly · **Status:** draft

You cannot govern what you cannot see. The inventory is the first thing built and the last thing to stop being maintained — every other artifact depends on it. A system that is not here is not approved to run.

Facts: [company brief](../reference/company-brief.md).

---

## 1. Register

Twelve fields in four groups. Every system in production needs all twelve.

### What is it?

| ID | System | Version | What it does |
|---|---|---|---|
| AI-001 | CreditDecision | <!-- TODO --> | Approves or declines instant consumer credit up to USD 5,000 / EUR 4,500, and sets a limit |
| AI-002 | FraudScore | Vendor-managed, version undisclosed | Scores every transaction for fraud likelihood, feeding a rules engine that blocks, flags, or passes |
| AI-003 | SupportBot | Launched 4 months ago | First-line customer service across app and website; hands complex cases to humans |
| AI-004 | CVScreen | Vendor API, version undisclosed | Ranks engineering CVs against a job description, producing a numeric fit score |
| AI-005 | CopyGen | Consumer-tier SaaS | Generates email subject lines, push notification text, and social posts |
| AI-006 | *Internal LLM code review* | <!-- TODO --> | **Pending confirmation** — a data science team member is experimenting with an internally hosted LLM for code review. No procurement record. Surfaced by the engineering survey. |

### Who owns it?

| ID | Business owner | Technical owner | Vendor or provider (and country) | Source |
|---|---|---|---|---|
| AI-001 | **Unassigned** <!-- TODO --> | Lead Data Scientist (de facto) | Built in-house | Known to IT |
| AI-002 | <!-- TODO --> | Head of Engineering, Payments | *Sentrel Defense* (US) | Known to IT; procured by Finance |
| AI-003 | Head of Product (on paper) | Engineering lead | Third-party LLM provider (US) | Known to IT |
| AI-004 | **Unassigned** <!-- TODO --> — Head of People is closest | <!-- TODO --> | *MeritFlow* (US) | **Shadow — HR team**, found via department survey |
| AI-005 | Head of Marketing (nominal) | None — scattered across 11 marketers | Consumer-tier LLM and copywriting SaaS (US) | **Shadow — Marketing**, found via expense report scan |
| AI-006 | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | **Shadow — Engineering**, found via survey |

**The business owner / technical owner split matters.** The technical owner can change or stop the system. The business owner owns the outcome and must have authority to pause it without assembling a committee. Collapsing them into one field is how systems end up owned by whoever built them. Decision rights per system: [08-raci-matrix.md](08-raci-matrix.md).

### What risk?

| ID | EU AI Act tier | Data processed | Cross-border | Affected people |
|---|---|---|---|---|
| AI-001 | HIGH | Transaction history, demographics (ZIP/postcode, age), employment status, credit bureau | Yes — EU→US; SCCs in place, **TIA two years stale** | ~8,000 credit applicants/day (US 6,200 · EU 1,800) |
| AI-002 | HIGH | Transaction metadata, customer ID, behavioural signals | Yes — EU→US, **no SCCs, no TIA** | All customers, ~4M transactions/day |
| AI-003 | LIMITED (step 5 score 16) | Customer messages, account details via internal API, conversation history | Yes — **no current TIA** | ~15,000 conversations/day, 60% of inbound |
| AI-004 | HIGH | Candidate CVs — names, contact details, employment history, education | Yes — **undocumented** | ~200 candidates/month, four offices |
| AI-005 | MINIMAL (step 5 score 6) | Customer segment descriptions, draft copy, competitor analysis — some personal, some commercially sensitive | Yes — **consumer-tier, no enterprise terms** | 11 marketers; output reaches all customers |
| AI-006 | **Not yet classified** | <!-- TODO: proprietary source code? --> | <!-- TODO --> | <!-- TODO --> |

### Is it governed?

| ID | Model card | Controls in place | Last formally reviewed | Status |
|---|---|---|---|---|
| AI-001 | **No** — open action | Manual review queue for appeals only | **Never** | Production |
| AI-002 | **No** | Vendor SOC 2 Type II (2023). No audit rights. | **Never** | Production |
| AI-003 | **No** | Profanity filter on outputs. No input scanning, no output validation. Logs 24h. | **Never** | Production |
| AI-004 | **No** | None. Vendor claims its model is "audited"; no documentation provided. | **Never** | Production |
| AI-005 | n/a | None. IT and procurement unaware of the accounts. | **Never** | **Unapproved** |
| AI-006 | **No** | <!-- TODO --> | **Never** | <!-- TODO: pilot? --> |

**Every model card field returns No.** This is the most common finding in a first-time inventory. The inventory does not fix it — it makes the gap visible and measurable. → program metric in [07](07-governance-scorecard.md).

---

## 2. Why organizations undercount

The real number of AI systems in production is typically two to three times what IT believes. Three sources of the gap:

| Source | What it looks like here |
|---|---|
| **Shadow IT** | Teams buy AI tools on company cards or free plans, outside procurement. Marketing, HR, and sales are the usual places. → CopyGen, CVScreen |
| **Embedded AI in SaaS** | AI features bundled into tools already in use — Salesforce Einstein, LinkedIn Recruiter scoring, Workday analytics, HubSpot content tools, Microsoft Copilot. Nobody installed them; they were switched on. → <!-- TODO: not yet swept --> |
| **AI APIs inside custom software** | Developers call model APIs directly inside internal tools. No procurement record, no ticket, nobody outside the team knows. → AI-006 |

**Rule of thumb:** if the first count is under ten systems in an organization of more than fifty people, the shadow AI has not been found yet. Athena Pay has 540 employees and a first count of five. <!-- TODO: the count is not credible yet — say so to the Council rather than presenting five as complete -->

## 3. Discovery — six paths

Not a census. A repeatable sweep.

| # | Path | What it surfaces | Cadence | Owner |
|---|---|---|---|---|
| 1 | IT and procurement records — every SaaS contract and software purchase, searched for AI keywords | Bought systems | At contract | <!-- TODO --> |
| 2 | SaaS AI features — log into Salesforce, Workday, LinkedIn, HubSpot, Notion, Microsoft 365, Google Workspace and check for anything labelled AI, Copilot, Einstein, or Smart | **Embedded AI nobody procured** | Quarterly | <!-- TODO --> |
| 3 | Department head survey — short form, two weeks, free tools included | Shadow IT | Quarterly | <!-- TODO --> |
| 4 | Expense report scan for AI vendors | Shadow IT on personal cards | Monthly | <!-- TODO --> |
| 5 | Engineering survey — which internal tools or APIs call a model, including internally hosted ones | AI-006 and systems like it | Quarterly | <!-- TODO --> |
| 6 | Job listings and internal channels — how teams describe their work and the tools they name | Use nobody filed a ticket for | Quarterly | <!-- TODO --> |

Paths 2, 5, and 6 are the ones most programs skip, and they are where the undercount lives.

## 4. Keeping it current — four triggers

| Trigger | Action |
|---|---|
| **Quarterly refresh** | Review every entry. Update owners. Add systems found since the last pass. Flag anything not reviewed in 12 months. |
| **Procurement** | Any new SaaS purchase or vendor contract mentioning AI adds an inventory entry **before the contract is signed**. |
| **Incident** | Any AI-related incident automatically creates or updates the entry for the system involved. → [04-incident-runbook.md](04-incident-runbook.md) |
| **Offboarding** | When a named owner leaves, the entry is updated within two weeks. No orphan systems. |

## 5. Open items

| Item | System | Owner | Due |
|---|---|---|---|
| Assign business owners | AI-001, AI-004 | CCO | Day 30 |
| Confirm or close AI-006 | AI-006 | <!-- TODO --> | Day 30 |
| Run the embedded-SaaS sweep (path 2) | — | <!-- TODO --> | Day 30 |
| Classify AI-006 once confirmed | AI-006 | <!-- TODO --> | <!-- TODO --> |
| Obtain version numbers from vendors | AI-002, AI-004 | <!-- TODO --> | <!-- TODO --> |
