# 08 · Accountability · RACI per System

**Pillar:** Accountability — the foundation the other five sit on · **Review cadence:** every 90 days · **Status:** draft

If naming who owns an AI failure takes more than five seconds, there is an accountability gap. Athena Pay's gap is total: zero of five systems has a formally assigned owner, and "whoever built it" is the de facto rule.

Facts: [company brief](../reference/company-brief.md) · Register: [02-ai-inventory.md](02-ai-inventory.md).

---

## 1. The four roles

| | Role | Meaning |
|---|---|---|
| **R** | Responsible | Does the work. Can be more than one person. |
| **A** | Accountable | Owns the outcome. **One person only.** |
| **C** | Consulted | Input before the decision. |
| **I** | Informed | Notified after the decision. |

### Three rules that decide whether this is real

1. **One A per row, by name.** Two means none. Write the person's name, not "Head of Engineering."
2. **A must have authority.** If they need permission from three people to pause the system, A is on the wrong person.
3. **Update every 90 days.** RACI rots faster than any other governance artifact — people change roles and the matrix silently stops being true.

## 2. The seven decisions

Every AI system needs an A on each of these. They are the decision points where "the algorithm did it" gets tested.

| # | Decision | Why it needs a named owner |
|---|---|---|
| 1 | Approve the use case | Someone decided this system should exist |
| 2 | Sign off on data and bias | The highest regulatory exposure sits here |
| 3 | Approve deployment | Nothing ships without a named approver |
| 4 | Set monitoring and review | Drift is invisible until someone is watching for it |
| 5 | Approve retraining or material change | A new version is a new system for governance purposes |
| 6 | Respond to incidents | At 2am, somebody has to have authority |
| 7 | Decommission | Pulling a revenue system is an executive decision |

## 3. Method — a 60-minute workshop per system

| Step | What happens |
|---|---|
| 1 · List candidates | Name every person who could plausibly hold a role. By name, not by title. |
| 2 · Fill the matrix | Map the seven decisions against the candidates. One A per row. |
| 3 · Stress-test | Can the A act on a complaint within 24 hours? Is there a backup? Can someone over-rule them? |
| 4 · Sign off | The A on row 1 signs the matrix. Store it with the model card. Review in 90 days. |

---

## 4. Worksheet — CreditDecision (AI-001)

Instant credit decisioning. In production since 2022, ~8,000 decisions/day, **no formal owner**.

**Candidates:** Lina Petrova (Head of Product) · Sven Koch (Head of Engineering) · Tomas Lindqvist (Lead Data Scientist) · Robert Chen (CCO) · Aoife O'Brien (EU MD, Dublin) · Anika Sorensen (CEO).

| Decision | Lina P.<br>Product | Sven K.<br>Eng | Tomas L.<br>Data | Robert C.<br>Compliance | Aoife O.<br>EU MD | Anika S.<br>CEO |
|---|---|---|---|---|---|---|
| 1 · Approve use case | <!-- TODO --> | | | | | |
| 2 · Sign off data and bias | | | | | | |
| 3 · Approve deployment | | | | | | |
| 4 · Set monitoring and review | | | | | | |
| 5 · Approve retraining or change | | | | | | |
| 6 · Respond to incidents | | | | | | |
| 7 · Decommission | | | | | | |

<!-- TODO: this assignment IS the decision — the brief deliberately leaves CreditDecision unowned. Three questions to answer in writing:
     (a) Does A sit with Product (owns the customer outcome) or Compliance (owns the regulatory exposure)?
     (b) Tomas built it — should he be A or R? Authority over a product belongs to someone who can stop it shipping.
     (c) Who is A on decommission? Pulling a live revenue product is not a middle-management call. -->

### The A list — single source of truth

| Row | Decision | A (name) |
|---|---|---|
| 1 | Use case | <!-- TODO --> |
| 2 | Data and bias | <!-- TODO --> |
| 3 | Deployment | <!-- TODO --> |
| 4 | Monitoring | <!-- TODO --> |
| 5 | Retrain or change | <!-- TODO --> |
| 6 | Incidents | <!-- TODO --> |
| 7 | Decommission | <!-- TODO --> |

### Stress test

| Question | Answer |
|---|---|
| Can the A act on a complaint within 24 hours? | <!-- TODO --> |
| Is a backup named for each A? | <!-- TODO --> |
| Can someone over-rule the named A, and is that documented? | <!-- TODO --> |
| Does each A have authority to pause without convening a committee? | <!-- TODO --> |
| Are all As named as people, not roles? | <!-- TODO --> |

### Sign-off

| | |
|---|---|
| Approved by (A on row 1) | <!-- TODO --> |
| Date | <!-- TODO --> |
| Stored with | [02-model-card-creditdecision.md](02-model-card-creditdecision.md) |
| Next review | 90 days from sign-off |
| Open follow-ups | <!-- TODO --> |

---

## 5. Remaining systems

One worksheet each. Copy §4.

| System | Workshop held | A on incidents | A on decommission | Next review |
|---|---|---|---|---|
| AI-002 FraudScore | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> | |
| AI-003 SupportBot | <!-- TODO --> | | | |
| AI-004 CVScreen | <!-- TODO --> | | | |
| AI-005 CopyGen | <!-- TODO --> | | | |
| AI-006 (pending) | <!-- TODO --> | | | |

<!-- TODO: FraudScore is vendor-supplied — the A on incidents must be an Athena Pay employee, not the vendor. A vendor cannot be accountable for a decision Athena Pay is answerable to its regulators for. -->

## 6. Why this is the foundation

Accountability is pillar 1 because the other five depend on it. A risk register with no owner is a list. A model card with no owner goes stale. A monitoring threshold with no owner alerts nobody. **Without a named A, every layer above collapses into documentation.**

Two years of operating a credit model with no clear owner is fixed in a 60-minute workshop. That is the cheapest governance work available here, which is why it goes in the first 30 days.
