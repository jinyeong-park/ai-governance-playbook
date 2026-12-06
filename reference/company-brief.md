# Athena Pay — Canonical Fact Sheet

*Fictional company. Facts adapted from an AI governance course case brief; vendor names changed. Every artifact in this repo cites these figures rather than restating them.*

---

## 1. Entity and footprint

| | |
|---|---|
| Parent | Athena Pay, Inc. — Delaware C-corp, San Francisco |
| EU subsidiary | Athena Pay (Ireland) Ltd — Dublin, serves EU customers |
| UK entity | Athena Pay (UK) Ltd — London (smaller, post-Brexit) |
| Founded | 2017 |
| Offices | San Francisco (HQ, engineering + data science), Dublin (EU ops), London (UK), New York (sales) |
| Employees | 540 globally (220 two years ago) |
| US customers | 3.1M across 50 states |
| EU customers | 800K across 14 member states, served from Dublin |
| Revenue (last FY) | USD 142M globally; EUR 28M from the EU |
| Funding | Series C, USD 180M (2024) · valuation USD 1.1B |
| Product | Mobile banking app, instant credit, peer-to-peer payments |

## 2. Regulatory position

| | |
|---|---|
| US licences | State money transmitter licences (49 states); FDIC partner bank model |
| EU licences | Payment institution under PSD2 (Central Bank of Ireland), EU passporting |
| UK licences | Authorised payment institution (FCA) |
| Primary regulators | CFPB, OCC, NYDFS (US) · Central Bank of Ireland (EU) · FCA (UK) |
| AI-relevant law | EU AI Act — Regulation (EU) 2024/1689, in force August 2024 · GDPR · UK GDPR · Colorado AI Act · NYC Local Law 144 · NIST AI RMF |

**Operating rule for this program:** every system is assessed under both US and EU frameworks, and the stricter requirement governs.

**Enforcement dates as stated in the course material:** unacceptable-risk bans from Feb 2025 · GPAI obligations from Aug 2025 · high-risk full compliance by Aug 2026 · high-risk in regulated products by Aug 2027 · Colorado AI Act reaches Athena Pay from Feb 2026.

> **Verify before relying:** these dates and the obligation scope come from the course material, not from primary sources, and several now sit in the past. Confirm against current law before using any date in an external document. Provision numbers are safer than dates. <!-- TODO: date-verification pass -->

## 3. Why now

- **New CEO, six months in** — Anika Sorensen, formerly Head of Compliance at a tier-one US bank. Knows what mature governance looks like; knows Athena Pay does not have it.
- **Series C investor pressure** — three lead investors flagged AI governance as a material gap in due diligence and expect a remediation plan.
- **Regulatory pincer** — EU AI Act high-risk obligations reach the Dublin entity; Colorado's AI Act and NYC LL144 reach US operations.
- **Operational scares** — the chatbot promised a customer a USD 50,000 loan; three EU customers filed GDPR Art. 22 requests on credit decisions; two US candidates filed EEOC complaints about CV screening.
- **Board question with no answer** — "Do we have AI risk?" The CEO had to say she did not know.

## 4. Stakeholders

| Name | Role | What they care about | How to work with them |
|---|---|---|---|
| Anika Sorensen | CEO (SF) | 90 days, not 12 months. Board-level accountability for AI risk. Will defend rigorous work publicly. | <!-- TODO --> |
| Robert Chen | Chief Compliance Officer (SF) | Direct manager. Wants combined US + EU AI exposure quantified for the next board meeting. Allocated 70% for 90 days. | <!-- TODO --> |
| Aoife O'Brien | EU Managing Director (Dublin) | EU AI Act readiness and Central Bank of Ireland scrutiny. Dotted-line stakeholder. | <!-- TODO --> |
| Jonas Weber | CTO (SF) | Engineering velocity. Skeptical of process for its own sake. Persuaded by clear rules and faster sign-off. | <!-- TODO --> |
| Tomas Lindqvist | Lead Data Scientist (SF) | Built CreditDecision. Defensive when challenged. Believes it is fair because the team checked. No documentation in two years. | <!-- TODO --> |
| Lina Petrova | Head of Product (SF) | Owns the chatbot roadmap. Does not want it pulled or restricted. Pushes back on anything that costs conversion. | <!-- TODO --> |
| David Adler | Head of People (SF) | Just learned the CV screener may need an Art. 22 disclosure and a LL144 bias audit. Unhappy, but open to help. | <!-- TODO --> |
| Mira Costa | Head of Marketing (NY) | Set up CopyGen on personal cards; did not realise it was AI procurement. Cooperative once she understands. | <!-- TODO --> |
| *Vacant* | Chief Data Officer | Role created two months ago. The likely long-term home for AI governance. | <!-- TODO --> |
| Outside counsel (US) | Privacy & AI practice | Strong on Colorado AI Act and NIST AI RMF. | <!-- TODO --> |
| Outside counsel (EU) | Dublin, financial services & privacy | Will defer to internal framing on EU AI Act questions. | <!-- TODO --> |

## 5. The five AI systems

### 5.1 CreditDecision — instant consumer credit decisioning · **HIGH**

| | |
|---|---|
| What it does | Approve/decline instant credit up to USD 5,000 (EUR 4,500 in EU markets), plus a credit limit |
| Built or bought | Built in-house, San Francisco data science team, 2022 |
| Model | Gradient-boosted trees on ~4 years of repayment, transaction, and demographic data. Single global model, retrained quarterly. |
| Volume | ~8,000 decisions/day (US 6,200 · EU 1,800) |
| Data | Transaction history, demographics incl. ZIP/postcode and age, self-reported employment, credit bureau pull (US and EU equivalents) |
| Cross-border | EU customer data processed in San Francisco. SCCs in place; Transfer Impact Assessment is two years old and predates relevant CJEU rulings. |
| Owner | Not formally assigned; lead data scientist is the de facto owner |
| Documentation | None. No model card. No bias audit since launch. No formal review, ever. |
| Incidents | 3× GDPR Art. 22 requests in six months challenging denials — all resolved by manual override, no root cause analysis. 2× CFPB complaints alleging adverse action notice deficiencies. |
| Controls | Manual review queue for appeals. Otherwise none. |
| Why high-risk | Creditworthiness assessment of natural persons — EU AI Act Annex III, point 5(b). US: ECOA, FCRA, CFPB adverse action rules. |

### 5.2 FraudScore — real-time fraud detection (vendor-supplied) · **HIGH**

| | |
|---|---|
| What it does | Scores every transaction for fraud likelihood; scores feed a rules engine that blocks, flags, or passes |
| Built or bought | Bought. Vendor: *Sentrel Defense* (fictional name), US-based security company, Boston |
| Volume | Every transaction — ~4M/day across US and EU |
| Data to vendor | Transaction metadata (amount, merchant, geography, device), customer ID, behavioural signals. EU data flows to US servers. |
| Owner | Head of Engineering, Payments. Procured by Finance. |
| Contract | Signed 2022, three-year term, auto-renews. Generic US-style DPA. No EU SCCs. No audit rights. |
| Data residency | All processing in the vendor's US data centres. EU flow has no SCCs and no TIA — likely GDPR Chapter V violation, not escalated. |
| Cost | USD 380,000/year |
| Documentation | Vendor SOC 2 Type II (2023). No model card. No ISO 42001 evidence. |
| Why high-risk | **Annex III, point 5(c)** — access to and enjoyment of essential private services, which covers access to financial services. Combined with the transfer gap and AI Act applicability via Dublin, this is the most urgent system. |

### 5.3 SupportBot — customer service chatbot (GenAI) · **LIMITED**

| | |
|---|---|
| What it does | First-line customer service across app and website; hands complex cases to humans |
| Built or bought | Built in-house on a third-party LLM API. Launched four months ago. Single global deployment. |
| Volume | ~15,000 conversations/day — 60% of inbound queries |
| Data flow | Customer messages, account details via internal API, conversation history — all sent to the provider's US servers, including EU customer data |
| Owner | Head of Product on paper; an engineering lead does the actual work |
| Controls | Profanity filter on outputs. No PII scanning on inputs. No structured output validation. Logs retained 24 hours only. |
| Cost | Budgeted USD 80,000/year, trending to USD 220,000. No alerts. |
| Incident | 14 March — told a US customer they could "definitely get a USD 50,000 loan from us today." CreditDecision's maximum is USD 5,000. The customer screenshotted it; the screenshot reached the CEO before the company knew. |
| Compliance flags | No AI disclosure to users (EU AI Act Art. 50). Output may constitute a regulated financial promise (UDAAP). PII handling undocumented. No current TIA for EU transfers. |
| Why limited-risk | Not an Annex III use case, but operationally hot and reputationally exposed. Treated with high-risk-equivalent controls regardless of tier. |

### 5.4 CVScreen — CV screening for engineering hires · **HIGH**

| | |
|---|---|
| What it does | Ranks CVs against a job description, produces a numeric "fit score" used to decide who to interview |
| Built or bought | Bought. Third-party API from *MeritFlow* (fictional name), an AI talent platform. |
| Volume | ~200 CVs/month, mostly engineering, across all four offices |
| Users | Four hiring managers, opt-in. They self-onboarded after a vendor pitch. |
| Owner | No clear owner. Procured informally through the People team. |
| Data flow | Candidate CVs (names, contact details, employment history, education) sent to vendor servers. No record of the vendor's downstream use. |
| Disclosure | None. Not in the candidate privacy notice. Candidates do not know AI is used. |
| Bias testing | None by Athena Pay. Vendor claims its model is "audited"; no documentation provided. |
| Compliance flags | EU: GDPR Art. 22 likely engaged for Dublin and London hires; EU AI Act Annex III, point 4(a) directly applicable. US: NYC LL144 annual independent bias audit and disclosure obligation in arrears; 2× EEOC complaints filed; Colorado AI Act reaches candidates in that state. |
| Why high-risk | Employment, recruitment, and selection of natural persons — Annex III, point 4(a). The cleanest high-risk case in the catalogue, and the most US-exposed. |

### 5.5 CopyGen — AI marketing copy (shadow IT) · **MINIMAL**

| | |
|---|---|
| What it does | Generates email subject lines, push notification text, and social posts |
| Built or bought | Bought — consumer-tier ChatGPT plans and a consumer AI copywriting SaaS, on personal credit cards, by individual marketers in SF, NY, and Dublin |
| Volume | Used daily by 11 marketers across three offices |
| Owner | Nominally Head of Marketing; in practice scattered |
| IT / procurement awareness | None. IT does not know the accounts exist. Procurement has no record. |
| Data flow | Marketers paste customer segment descriptions, draft copy, and competitor analysis into the tools. Some is personal data or commercially sensitive. EU customer segments occasionally reach US consumer-tier plans with no enterprise data protections. |
| Incident | An email push went out with the subject line "Get cash today!" — flagged by external compliance review as potentially misleading under both US TILA advertising rules and EU consumer credit advertising rules. The line was auto-generated. |
| Why it matters | Minimal tier, but four governance failures at once: shadow IT, uncontrolled procurement, unreviewed AI output reaching customers, and unmanaged cross-border transfers. |

### 5.6 Internal LLM code review (AI-006) — **pending confirmation** · *not yet classified*

| | |
|---|---|
| What it does | A data science team member is experimenting with an internally hosted LLM for code review |
| How it surfaced | Engineering survey, during the first inventory pass |
| Procurement record | **None** |
| Status | Not yet in the inventory. Following up within two weeks. |
| Why it matters | It is the third undercount pattern — a model called from inside custom software, with no contract and no ticket. A system of this kind will not appear in any procurement search. |

<!-- TODO: confirm scope, data (proprietary source code?), hosting, and whether output influences merge decisions. If it gates merges, the governance question changes. -->

## 6. Day 1 maturity baseline

| Pillar | Where Athena Pay is today |
|---|---|
| Accountability | No formal owners for any of the 5 systems. "Whoever built it" is the de facto rule. |
| Risk management | No risk classification, no register, no pre-launch assessments. Risk surfaces when something breaks. |
| Transparency | Zero model cards. No AI inventory. No user disclosure on the chatbot or the CV screener. |
| Fairness | No bias testing on CreditDecision or CVScreen. Vendor claims unverified. 3× GDPR Art. 22 complaints in six months. |
| Privacy | PII flows to two third parties without scanning. EU data crosses to the US without current SCCs. Marketers paste segments into consumer tools. Customer logs not retained for audit. |
| Compliance | EU AI Act exposure unquantified for Dublin. GDPR exposure on three systems. NYC LL144 obligation in arrears. Two EEOC complaints unresolved. No regulator notification process. |

Across all six pillars: between **Nonexistent** and **Ad-hoc**.

## 7. The mandate

First AI Governance Lead, globally scoped. Reports to the CCO (San Francisco), dotted line to the EU Managing Director (Dublin). 90 days to deliver a credible program covering both US and EU operations. Access to every stakeholder; no dedicated team, no budget allocation yet.

## 8. Known gaps in the brief

Documented assumptions, because real briefing packs are never complete.

| Gap | Assumption made | Who would confirm |
|---|---|---|
| No record of the CVScreen vendor's downstream data use | <!-- TODO --> | Vendor + outside counsel |
| Inventory is incomplete ("more to discover in marketing and HR"); 540 employees with a first count of 5 is not credible | <!-- TODO --> | IT, procurement, department heads |
| AI-006 scope, data, and whether it gates merges | <!-- TODO --> | Engineering, lead data scientist |
| Embedded AI in existing SaaS has not been swept at all | <!-- TODO --> | IT, SaaS admins |
| FraudScore model internals undisclosed by the vendor | <!-- TODO --> | Vendor, under audit rights to be negotiated |
| CreditDecision feature list not fully documented | <!-- TODO --> | Lead data scientist |
| No stated retention policy for SupportBot conversation logs | <!-- TODO --> | Engineering, DPO |
