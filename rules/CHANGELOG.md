# Rules changelog

Every change to `rules/` is recorded here. Governance needs an audit trail of
its own rule changes, not only of the decisions made under them: "which version
of the law did you classify this under?" is a question with a date attached.

**How to make a regulatory change**

1. Verify the change against a primary source. Update `last_verified` and
   `verified_by` on the affected framework in `rules/frameworks.yaml`.
2. Edit the rule — a provision in `rules/classification.yaml`, a predicate in
   `rules/controls.yaml`, or a scope in `rules/frameworks.yaml`.
3. Bump `version` on every file you touched.
4. `python3 scripts/check.py --impact` — this names the systems whose tier or
   obligations moved. That output is the re-review queue.
5. Re-derive and re-approve each affected classification, bumping its
   `derived_under`. Record the judgement in `decisions.log.yaml`.
6. `python3 scripts/check.py --snapshot` to set the new baseline, once the
   re-reviews are done and not before.
7. Add an entry below.

A version is `YYYY-MM-DD.N`. Entries are newest first.

---

## 2026-12-06.1 — initial rule set

Extracted the classification method and control set from the markdown artifacts
into executable rules. Three corrections surfaced in the process, which is the
argument for the data layer in one paragraph:

- **`ecoa_fcra` split into `ecoa` and `fcra`.** The crosswalk had carried two
  separate US statutes under one identifier. The framework registry would not
  accept it, because each has its own instrument, authority, and scope. ECOA
  drives the statement of specific reasons; FCRA attaches through the consumer
  report. AN-04 now cites both.
- **`Art. 50` corrected to `Art. 50(1)`** in the gold set, the AI-003 record,
  and the risk map. Art. 50 has several subsections and only 50(1) carries the
  direct-interaction disclosure. The checker caught this on its first run.
- **`subject_matter_scope` added to every framework.** Territorial scope alone
  made NYC LL144 appear to reach the credit model: New York state, therefore in
  scope. LL144 governs automated employment decision tools. A framework now
  reaches a system only when territory *and* subject matter both apply.

Also recorded as a modelling decision: **Art. 50(2)** (marking of AI-generated
content) is an obligation that attaches to the *content*, not a tier
determinant. Treating it as tier-determining would classify AI-005 as Limited
on the strength of generating marketing copy, which contradicts the worked
answer of Minimal at score 6 and would overstate the obligation.

Not verified against primary sources: every date in `frameworks.yaml`. The
staged EU AI Act dates come from the course material, several now sit in the
past, and the amendment position has not been checked. `scripts/check.py`
reports this on every run rather than leaving it in a prose caveat.
