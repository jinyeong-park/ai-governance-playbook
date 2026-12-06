# 04 · AI Incident Response Runbook

**Owner:** Chief Compliance Officer · **Tested by:** tabletop exercise, Day 31–60 · **Status:** draft

Covers incidents where an AI system causes or threatens harm, regulatory breach, or material reputational damage. Sits alongside — not inside — the security incident process, because the detection signals are different. Facts: [company brief](../reference/company-brief.md).

---

## 1. What counts as an AI incident

| Type | Example from Athena Pay |
|---|---|
| Harmful or false output reaching a customer | SupportBot promised a USD 50,000 loan against a USD 5,000 maximum |
| Regulated promise or misleading claim | CopyGen generated "Get cash today!" |
| Automated decision rights breach | 3× GDPR Art. 22 requests on credit denials |
| Discriminatory outcome, alleged or found | 2× EEOC complaints on CV screening |
| Unauthorised data flow | EU customer data to a US vendor with no SCCs |
| Model failure or drift | <!-- TODO --> |
| Shadow AI discovered | CopyGen on personal credit cards |

## 2. Severity

| Sev | Definition | Response time | Who is told |
|---|---|---|---|
| **1** | Customer or candidate harmed, or a regulator-notifiable event | Immediate | CEO, CCO, EU MD, counsel |
| **2** | Harmful output reached a person; no confirmed harm yet | <!-- TODO --> | CCO, system owner, comms |
| **3** | Control failure, caught internally, no external exposure | <!-- TODO --> | System owner, Council |
| **4** | Policy breach, no exposure | <!-- TODO --> | Line manager, Council log |

<!-- TODO: notification clocks differ — GDPR Art. 33 (72h), EU AI Act Art. 73 serious incidents, Colorado AG notification for discrimination, and the CBI's own expectations. Map each to a named owner and a timer. -->

## 3. The sequence

```
Detect → Contain → Assess → Notify → Remediate → Review
```

| Step | Actions | Owner |
|---|---|---|
| **Detect** | Channels: customer support flag, social/press, regulator contact, monitoring alert, employee report | <!-- TODO --> |
| **Contain** | Decide fast: disable the feature, add a guardrail, or route to humans. Pre-agree who can pull a system without waiting for a meeting. | <!-- TODO: this authority must be named in advance --> |
| **Assess** | Scope: who was affected, in which jurisdictions, how many, over what period. **Preserve logs first.** | <!-- TODO --> |
| **Notify** | Internal, then affected individuals, then regulators per the clocks above | CCO + counsel |
| **Remediate** | Fix the control, not just the instance | System owner |
| **Review** | Root cause, within 10 working days; written, filed, and the control added to the [crosswalk](../reference/framework-crosswalk.md) | <!-- TODO --> |

**Log retention is a precondition, not a detail.** SupportBot retains conversation logs for 24 hours. An incident reported on day three cannot be investigated. → control AT-05.

## 4. Tabletop — the SupportBot incident

**Scenario.** On 14 March, SupportBot tells a US customer they can "definitely get a USD 50,000 loan from us today." The maximum is USD 5,000. The customer screenshots it and posts it. **The screenshot reaches the CEO before anyone internally knows.**

| Question | Answer |
|---|---|
| How should this have been detected? | <!-- TODO: output validation on claims, not a profanity filter — AT-03 --> |
| Severity | <!-- TODO --> |
| Was the output a regulated financial promise? | <!-- TODO: UDAAP analysis with US counsel --> |
| Could we reconstruct the conversation? | <!-- TODO: with 24h retention, probably not — state it plainly --> |
| How many other customers got similar answers? | <!-- TODO: unanswerable today. That is the finding. --> |
| Who could have disabled the bot, and in how long? | <!-- TODO --> |
| What did the customer get? | <!-- TODO: remedy --> |
| What control stops a recurrence? | AT-03 output validation, AT-05 retention, AN-01 disclosure → [05](05-genai-controls-supportbot.md) |
| What would we have told the CFPB? | <!-- TODO --> |

**Tabletop findings:** <!-- TODO: run it with Product, Engineering, Support, Comms, and counsel. Lina Petrova owns the roadmap and will resist restrictions — she should be in the room when the gap is demonstrated, not after. -->

## 5. Communications

| Audience | Who speaks | Pre-approved holding line |
|---|---|---|
| Affected customer | <!-- TODO --> | <!-- TODO --> |
| Press / social | <!-- TODO --> | <!-- TODO --> |
| Regulator | CCO + counsel | <!-- TODO --> |
| Board | CEO | <!-- TODO --> |
| Employees | <!-- TODO --> | <!-- TODO --> |

## 6. Incident log

| ID | Date | System | Sev | Summary | Root cause | Control added | Closed |
|---|---|---|---|---|---|---|---|
| INC-001 | 14 Mar | SupportBot | <!-- TODO --> | USD 50,000 loan claim | <!-- TODO --> | <!-- TODO --> | <!-- TODO --> |
| INC-002 | <!-- TODO --> | CopyGen | | "Get cash today!" subject line | | | |
