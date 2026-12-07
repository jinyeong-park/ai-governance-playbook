#!/usr/bin/env python3
"""Intake: register a new AI system and get back its tier and its obligations.

This is the entry point the playbook was missing. Everything else in the repo
reads records that already exist; this is how a record comes into being.

The discipline it enforces is the one the whole repo argues for:

    the operator supplies FACTS
    rules/classification.yaml decides the TIER
    rules/controls.yaml decides the OBLIGATIONS
    a human APPROVES

So there is deliberately no question that asks what the risk tier is. You
cannot talk your system into a lower tier here, and you cannot score it into a
higher one: step 5 is only asked when the rules could not settle the tier on
their own, which is the one situation the method allows it.

The question set is NOT hardcoded. It is derived by parsing every predicate in
rules/classification.yaml and rules/controls.yaml and collecting the variables
they actually reference. Add an Annex III category whose test needs a new fact
and intake starts asking for that fact on the next run. If a predicate
references a variable intake does not know how to ask for, it refuses to run
rather than writing a record with a silent hole in it.

Usage
-----
  intake.py                      interactive
  intake.py --questions          print the question set (for an LLM to fill)
  intake.py --answers a.yaml     non-interactive, from an answers file
  intake.py --answers a.yaml --dry-run    derive and report, write nothing
  intake.py --answers a.yaml --out /tmp/x.yaml    write somewhere else

The --questions / --answers pair is the agent boundary. An LLM reads the
questions, extracts the facts from a system description, and writes the
answers file; the rules do the rest. The LLM never picks the tier.
"""
from __future__ import annotations
import argparse, ast, datetime, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import yaml
import check  # reuse load/derive/obligations/namespace - intake must not re-implement them

ROOT = check.ROOT

# Variables that predicates may reference but intake must never ask for,
# because they are derived rather than asserted.
DERIVED = {"tier", "score"}

# A helper in a predicate reads record fields without naming them, so the
# dependency is invisible to the parser. in_state('NY') needs us_states.
# Undeclared, that fact would simply never be asked for - which is how NYC
# LL144's applicability would have gone unasked on every intake.
HELPER_FACTS = {"in_state": {"us_states"}}


# --------------------------------------------------------------- schema access
def schema() -> dict:
    return check.load("schema/system.schema.json")


def enum_at(path: list[str]) -> list:
    node = schema()
    for key in path:
        node = node["properties"][key]
    if "enum" in node:
        return [v for v in node["enum"] if v is not None]
    if node.get("type") == "array":
        return [v for v in node["items"].get("enum", []) if v is not None]
    raise KeyError(f"no enum at {'/'.join(path)}")


# --------------------------------------------------------------- the fact table
# Each entry says how to ask for one predicate variable and where the answer
# lives in the record. The record path mirrors check.namespace(); if the two
# ever disagree, intake would write records the checker reads differently, so
# this table and that function are a pair that must be changed together.
def fact_table() -> dict[str, dict]:
    return {
        "use_case": dict(
            q="What does the system do? (drives every rule, so pick the closest)",
            kind="enum", options=enum_at(["use_case"]), path=["use_case"],
            help="'other' is honest when nothing fits; it yields no tier rather than a guess."),
        "build_type": dict(
            q="How did it get here?",
            kind="enum", options=enum_at(["build_type"]), path=["build_type"]),
        "lifecycle_stage": dict(
            q="Where is it in its life?",
            kind="enum", options=enum_at(["lifecycle_stage"]), path=["lifecycle_stage"]),
        "jurisdictions": dict(
            q="Which jurisdictions does it operate in?",
            kind="multi", options=enum_at(["jurisdictions"]), path=["jurisdictions"]),
        "us_states": dict(
            q="Which US states? (two-letter codes, or * for nationwide)",
            kind="list", path=["us_states"],
            ask_when=lambda a: "US" in (a.get("jurisdictions") or []),
            help="NYC LL144 and the Colorado AI Act reach a system through this field."),
        "personal_data": dict(
            q="Does it process personal data?",
            kind="bool", path=["personal_data"]),
        "special_category_data": dict(
            q="Any special category data (GDPR Art. 9)?",
            kind="bool_null", path=["special_category_data"],
            ask_when=lambda a: a.get("personal_data") is True),
        "affects_access_to_financial_services": dict(
            q="Can its output deny or restrict someone's access to a financial service?",
            kind="bool_null", path=["affects_access_to_financial_services"],
            help="This is the Annex III 5(c) test. A fraud model that freezes accounts is high-risk; "
                 "one that only ranks cases for human review is a different question."),
        "gates_merges": dict(
            q="For developer tooling: does its output block a merge?",
            kind="bool_null", path=["gates_merges"]),
        "has_vendor": dict(
            q="Is there a third-party vendor behind it?",
            kind="bool", path=None,
            help="Answering yes asks for the vendor's name and country."),
        "transfers_out_of_eea_occurs": dict(
            q="Does personal data leave the EEA?",
            kind="bool", path=["transfers_out_of_eea", "occurs"],
            ask_when=lambda a: "EU" in (a.get("jurisdictions") or [])),
        "transfer_mechanism": dict(
            q="Under which transfer mechanism?",
            kind="enum", options=enum_at(["transfers_out_of_eea", "mechanism"]),
            path=["transfers_out_of_eea", "mechanism"],
            ask_when=lambda a: a.get("transfers_out_of_eea_occurs") is True),
        "tia_status": dict(
            q="Transfer impact assessment status?",
            kind="enum", options=enum_at(["transfers_out_of_eea", "tia_status"]),
            path=["transfers_out_of_eea", "tia_status"],
            ask_when=lambda a: a.get("transfers_out_of_eea_occurs") is True),
        "volume_per_day": dict(
            q="Roughly how many people or items does it affect per day?",
            kind="number_null", path=["affects", "volume_per_day"]),
    }


# --------------------------------------------- which facts do the rules need?
def referenced_variables(rules: dict, controls: dict) -> set[str]:
    """Every identifier appearing in any predicate in the rules files."""
    exprs: list[str] = []
    for group in ("step3_prohibited", "step4_high_risk", "step_transparency"):
        exprs += [r["test"] for r in rules.get(group, [])]
    for c in controls["controls"]:
        if c.get("scope") != "organisation":
            exprs.append(c.get("applies_when", "True"))
    for ref in (r for c in controls["controls"] for r in (c.get("refs") or [])):
        if ref.get("applies_if"):
            exprs.append(ref["applies_if"])

    names: set[str] = set()
    for e in exprs:
        try:
            tree = ast.parse(e, mode="eval")
        except SyntaxError:
            print(f"warning: could not parse predicate {e!r}", file=sys.stderr)
            continue
        found = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        for helper, implied in HELPER_FACTS.items():
            if helper in found:
                found |= implied
        names |= found
    return names - DERIVED - set(HELPER_FACTS) - {"True", "False", "None"}


def needed_facts(rules: dict, controls: dict) -> tuple[dict, dict]:
    """Split the fact table into what must be asked and what is optional.

    Required = the schema demands the field, OR some predicate reads it.
    Optional = the schema allows it but no rule currently reads it. Keeping
    that group visible rather than dropping it is the point: it says which
    recorded facts are decorative today, and a fact moves into the required
    group by itself the moment a rule starts reading it.
    """
    table = fact_table()
    wanted = referenced_variables(rules, controls)
    schema_required = set(schema()["required"])

    missing = sorted(wanted - set(table))
    if missing:
        sys.exit(
            "intake cannot run: the rules reference fact(s) it does not know how to ask for:\n"
            + "".join(f"  - {m}\n" for m in missing)
            + "\nAdd each to fact_table() in scripts/intake.py, and to check.namespace()\n"
              "if it is not exposed there yet. Refusing rather than writing a record\n"
              "with an unasked fact in it.")

    def is_required(key: str, spec: dict) -> bool:
        if key in wanted:
            return True
        path = spec.get("path")
        return bool(path) and path[0] in schema_required

    req = {k: v for k, v in table.items() if is_required(k, v)}
    opt = {k: v for k, v in table.items() if k not in req}
    return req, opt


# --------------------------------------------------------------- asking
def ask_one(key: str, spec: dict) -> object:
    if spec.get("help"):
        print(f"\n  \033[2m{spec['help']}\033[0m")
    kind = spec["kind"]
    while True:
        if kind in ("enum",):
            opts = spec["options"]
            print(f"\n{spec['q']}")
            for i, o in enumerate(opts, 1):
                print(f"  {i}) {o}")
            raw = input("> ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(opts):
                return opts[int(raw)]
            if raw in opts:
                return raw
        elif kind == "multi":
            opts = spec["options"]
            print(f"\n{spec['q']}  (comma-separated: {', '.join(opts)})")
            raw = [x.strip().upper() for x in input("> ").split(",") if x.strip()]
            if raw and all(x in opts for x in raw):
                return raw
        elif kind == "list":
            print(f"\n{spec['q']}")
            return [x.strip().upper() for x in input("> ").split(",") if x.strip()]
        elif kind in ("bool", "bool_null"):
            suffix = " [y/n/unknown]" if kind == "bool_null" else " [y/n]"
            raw = input(f"\n{spec['q']}{suffix}\n> ").strip().lower()
            if raw in ("y", "yes"):
                return True
            if raw in ("n", "no"):
                return False
            if kind == "bool_null" and raw in ("", "u", "unknown", "?"):
                return None
        elif kind == "number_null":
            raw = input(f"\n{spec['q']} [number, or blank for unknown]\n> ").strip()
            if not raw:
                return None
            try:
                return float(raw) if "." in raw else int(raw)
            except ValueError:
                pass
        print("  not a valid answer - try again")


def collect_interactive(req: dict[str, dict], opt: dict[str, dict]) -> dict:
    answers: dict = {}
    print("\n" + "=" * 64)
    print("AI system intake")
    print("=" * 64)
    print("Facts only. The rules derive the tier; nothing here asks you for it.")

    print(f"\n--- {len(req)} fact(s) the rules need ---")
    for key, spec in req.items():
        when = spec.get("ask_when")
        if when and not when(answers):
            continue
        answers[key] = ask_one(key, spec)

    if opt:
        print(f"\n--- {len(opt)} fact(s) recorded but not currently rule-bearing ---")
        print("No predicate reads these today. Blank is allowed; they become")
        print("required by themselves if a rule starts reading them.")
        for key, spec in opt.items():
            when = spec.get("ask_when")
            if when and not when(answers):
                continue
            answers[key] = ask_one(key, spec)

    print("\n" + "-" * 64)
    answers["name"] = input("System name\n> ").strip()
    answers["purpose"] = input("\nPurpose, two sentences in plain language\n> ").strip()
    answers["owner_business"] = input("\nBusiness owner (who can pause it), or blank if unassigned\n> ").strip() or None
    answers["owner_technical"] = input("\nTechnical owner (who can change or stop it), or blank\n> ").strip() or None
    if answers.get("has_vendor"):
        answers["vendor_name"] = input("\nVendor name\n> ").strip()
        answers["vendor_country"] = input("Vendor country\n> ").strip()
    answers["source"] = input("\nWhere did these facts come from?\n> ").strip() or "intake interview"
    answers["asserted_by"] = input("Who is asserting them?\n> ").strip() or None
    return answers


# --------------------------------------------------------------- record build
def put(d: dict, path: list[str], value) -> None:
    for key in path[:-1]:
        d = d.setdefault(key, {})
    d[path[-1]] = value


def next_id() -> str:
    used = {s["id"] for s in check.systems()}
    for n in range(1, 1000):
        cand = f"AI-{n:03d}"
        if cand not in used:
            return cand
    sys.exit("no free system id")


def build_record(answers: dict, facts: dict[str, dict], sid: str) -> dict:
    rec: dict = {
        "id": sid,
        "name": answers.get("name") or sid,
        "purpose": answers.get("purpose") or "",
        "owners": {"business": answers.get("owner_business"),
                   "technical": answers.get("owner_technical")},
        "governance": {"model_card": None, "model_card_status": "missing",
                       "controls_implemented": [], "controls_partial": []},
        "record": {"status": "proposed",
                   "source": answers.get("source") or "intake",
                   "asserted_by": answers.get("asserted_by"),
                   "asserted_at": datetime.date.today().isoformat(),
                   "approved_by": None},
    }
    for key, spec in facts.items():
        if key not in answers or spec.get("path") is None:
            continue
        put(rec, spec["path"], answers[key])
    if answers.get("has_vendor"):
        rec["vendor"] = {"name": answers.get("vendor_name") or "unknown",
                         "country": answers.get("vendor_country") or "unknown"}
    # transfers_out_of_eea requires 'occurs' whenever the object exists at all
    if "transfers_out_of_eea" in rec and "occurs" not in rec["transfers_out_of_eea"]:
        rec["transfers_out_of_eea"]["occurs"] = False
    return rec


def classify(rec: dict, answers: dict, rules: dict, interactive: bool) -> dict:
    """Derive the tier. Step 5 is asked only if the rules could not settle it."""
    rec.setdefault("classification", {"tier": None, "status": "proposed"})
    d = check.derive(rec, rules)

    if d["via"] == "insufficient_information":
        sev = answers.get("severity")
        lik = answers.get("likelihood")
        if interactive and sev is None:
            print("\n" + "-" * 64)
            print("No rule settled the tier, so step 5 applies - and only now.")
            print("Step 5 produces a recommendation. It can never promote a step 4 non-match.")
            for label, scale in (("Severity", rules["step5_scoring"]["severity_scale"]),
                                 ("Likelihood", rules["step5_scoring"]["likelihood_scale"])):
                print(f"\n{label}:")
                for k in sorted(scale, reverse=True):
                    print(f"  {k}) {scale[k]}")
                val = None
                while val not in range(1, 6):
                    raw = input("> ").strip()
                    val = int(raw) if raw.isdigit() else None
                if label == "Severity":
                    sev = val
                else:
                    lik = val
        if sev and lik:
            rec["classification"]["step5"] = {
                "severity": sev, "likelihood": lik, "score": sev * lik,
                "severity_reason": answers.get("severity_reason"),
                "likelihood_reason": answers.get("likelihood_reason")}
            d = check.derive(rec, rules)

    basis = None
    if d["provision"]:
        label = None
        for group in ("step3_prohibited", "step4_high_risk", "step_transparency"):
            for r in rules.get(group, []):
                if r["provision"] == d["provision"]:
                    label = r["label"]
        basis = {"framework": rules["framework"], "provision": d["provision"],
                 "label": label, "source": None}

    rec["classification"].update({
        "tier": d["tier"], "basis": basis, "step4_match": d["step4_match"],
        "controls_posture": "tier_appropriate" if d["tier"] else None,
        "classified_by": "rules/classification.yaml " + str(rules.get("version")),
        "classified_at": datetime.date.today().isoformat(),
        "next_review": None,
        "derived_under": {"classification_rules": rules.get("version"),
                          "frameworks": check.load("rules/frameworks.yaml").get("version")},
        "status": "proposed"})
    return d


# --------------------------------------------------------------- reporting
def report(rec: dict, d: dict, controls: dict, rules: dict) -> None:
    print("\n" + "=" * 64)
    print(f"{rec['id']}  {rec['name']}")
    print("=" * 64)
    tier = d["tier"]
    print(f"\n  tier:      {tier if tier else 'UNDETERMINED'}")
    print(f"  derived:   {d['via']}")
    if d["provision"]:
        print(f"  basis:     {rules['framework']} {d['provision']}")
    if d["step4_match"]:
        print(f"  step 4:    {d['step4_match']}")
    if d["score"]:
        print(f"  step 5:    score {d['score']} (recommendation only)")
    if tier == "unacceptable":
        # Deliberately no obligation checklist here. Art. 5 is a prohibition,
        # not a high bar: there is no control set that makes the system lawful.
        # Printing 9 boxes to tick would read as a compliance pathway and is
        # the single most dangerous thing this tool could say.
        print("\n  *** Art. 5 PROHIBITION - no compliance pathway exists. ***\n")
        print("  No obligation checklist is produced for a prohibited system.")
        print("  Controls do not make this lawful. The actions are:\n")
        print("    1. Do not deploy. If it is already running, stop it today.")
        print("    2. Escalate to the Governance Council and Legal immediately")
        print("       (artifacts/09-council-terms-of-reference.md).")
        print("    3. Log the decision in decisions.log.yaml with the Art. 5 basis.")
        print("    4. If the business need is real, the question is whether a")
        print("       different system design falls outside Art. 5 - which is a")
        print("       new intake, not a remediation of this one.")
        return

    if tier is None:
        print("\n  No rule fired and no step 5 score. That is a finding, not a blank:")
        print("  the facts are insufficient to classify. Fill the gaps and re-run.")

    obl = check.obligations(rec, tier, controls)
    print(f"\n  {len(obl)} control(s) apply:\n")
    for c in obl:
        print(f"  [ ] {c['id']}  {c['name']}")
        for r in c.get("refs") or []:
            if r.get("applies_if"):
                print(f"         {r['framework']}: {r['provision']}  (if {r['applies_if']})")
            else:
                print(f"         {r['framework']}: {r['provision']}")
    print("\n  Every box is unchecked. governance.controls_implemented is empty,")
    print("  because nothing has been evidenced yet - that is the honest start.")


def main() -> int:
    ap = argparse.ArgumentParser(description="Register a new AI system and derive its obligations.")
    ap.add_argument("--answers", metavar="FILE", help="YAML answers file (non-interactive)")
    ap.add_argument("--questions", action="store_true", help="print the question set and exit")
    ap.add_argument("--dry-run", action="store_true", help="derive and report, write nothing")
    ap.add_argument("--out", metavar="PATH", help="write the record here instead of data/systems/")
    ap.add_argument("--id", metavar="AI-00N", help="use this id instead of the next free one")
    args = ap.parse_args()

    rules = check.load("rules/classification.yaml")
    controls = check.load("rules/controls.yaml")
    req, opt = needed_facts(rules, controls)
    facts = {**req, **opt}

    if args.questions:
        out = {"note": "Facts to extract. Answer these and nothing else; the tier is "
                       "derived from them, never supplied. required: false means no "
                       "rule reads it today - answer it if known, omit it if not.",
               "rules_version": rules.get("version"),
               "questions": [
                   {"key": k,
                    "required": k in req,
                    **({"ask_only_if": "answers to earlier questions make it relevant"}
                       if v.get("ask_when") else {}),
                    "question": v["q"], "answer_kind": v["kind"],
                    **({"options": v["options"]} if v.get("options") else {}),
                    **({"note": v["help"]} if v.get("help") else {})}
                   for k, v in facts.items()],
               "also_required": ["name", "purpose", "owner_business", "owner_technical",
                                 "source", "asserted_by"],
               "only_if_has_vendor": ["vendor_name", "vendor_country"],
               "only_if_no_rule_settles_the_tier": ["severity", "likelihood"]}
        print(yaml.safe_dump(out, sort_keys=False, allow_unicode=True))
        return 0

    if args.answers:
        with open(args.answers) as f:
            answers = yaml.safe_load(f) or {}
        interactive = False
    else:
        answers = collect_interactive(req, opt)
        interactive = True

    sid = args.id or next_id()
    rec = build_record(answers, facts, sid)
    d = classify(rec, answers, rules, interactive)
    report(rec, d, controls, rules)

    if args.dry_run:
        print("\n--dry-run: nothing written.")
        return 0

    slug = re.sub(r"[^a-z0-9]+", "-", rec["name"].lower()).strip("-") or "system"
    dest = pathlib.Path(args.out) if args.out else ROOT / f"data/systems/{sid}-{slug}.yaml"
    if dest.exists():
        sys.exit(f"refusing to overwrite {dest}")
    header = (f"# {sid} {rec['name']}\n"
              f"# Created by scripts/intake.py on {datetime.date.today().isoformat()}.\n"
              f"# classification.status and record.status are both 'proposed': the rules\n"
              f"# derived the tier, but no human has approved it yet. Promote only after\n"
              f"# review - see artifacts/09-council-terms-of-reference.md.\n\n")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(header + yaml.safe_dump(rec, sort_keys=False, allow_unicode=True))

    print(f"\nwritten: {dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest}")
    print("status:  proposed (both the record and the classification)")
    print("\nNext:")
    print("  1. python3 scripts/check.py        # it must stay green")
    print("  2. add the system to artifacts/02-ai-inventory.md and 01-risk-map.md")
    print("     (check.py fails until the markdown agrees with the data)")
    print("  3. a human reviews, then promotes status to approved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
