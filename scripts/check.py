#!/usr/bin/env python3
"""Consistency and rules check for the AI governance data layer.

Run:  python3 scripts/check.py
      python3 scripts/check.py --obligations AI-004

What it does, in order:

1. Validates every system record in data/systems/ against schema/system.schema.json.
2. Derives each system's EU AI Act tier from rules/classification.yaml, with the
   recorded classification HIDDEN, and compares the derivation to the record.
   A mismatch means the data and the rules disagree, which is the failure mode a
   folder of markdown cannot detect.
3. Runs the gold set in evals/gold/classification.yaml against the rules.
4. Evaluates rules/controls.yaml applicability per system and reports control
   coverage.
5. Checks the markdown artifacts still agree with the data - every system id is
   present in the inventory, and the tier shown in the risk map matches.

Exits non-zero if anything fails, so it can gate a commit.

`test` and `applies_when` expressions are evaluated with no builtins available,
against a fixed namespace. The rule files are repository content, not input.
"""
from __future__ import annotations
import argparse, glob, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAIL: list[str] = []
WARN: list[str] = []


def load(p: str):
    with open(ROOT / p) as f:
        return yaml.safe_load(f) if p.endswith((".yaml", ".yml")) else json.load(f)


def systems() -> list[dict]:
    out = []
    for f in sorted(glob.glob(str(ROOT / "data/systems/*.yaml"))):
        with open(f) as fh:
            d = yaml.safe_load(fh)
        d["__file"] = pathlib.Path(f).name
        out.append(d)
    return out


def namespace(s: dict, tier=None) -> dict:
    t = s.get("transfers_out_of_eea") or {}
    a = s.get("affects") or {}
    return {
        "use_case": s.get("use_case"),
        "build_type": s.get("build_type"),
        "lifecycle_stage": s.get("lifecycle_stage"),
        "jurisdictions": s.get("jurisdictions") or [],
        "us_states": s.get("us_states") or [],
        "personal_data": bool(s.get("personal_data")),
        "special_category_data": s.get("special_category_data"),
        "affects_access_to_financial_services": s.get("affects_access_to_financial_services"),
        "gates_merges": s.get("gates_merges"),
        "has_vendor": s.get("vendor") is not None,
        "transfers_out_of_eea_occurs": bool(t.get("occurs")),
        "transfer_mechanism": t.get("mechanism"),
        "tia_status": t.get("tia_status"),
        "tier": tier,
        "score": ((s.get("classification") or {}).get("step5") or {}).get("score"),
        "volume_per_day": a.get("volume_per_day"),
    }


def predicate(expr: str, ns: dict, where: str) -> bool:
    try:
        return bool(eval(expr, {"__builtins__": {}}, ns))  # noqa: S307 - repo-owned rules
    except Exception as e:
        FAIL.append(f"{where}: predicate failed to evaluate: {expr!r} ({type(e).__name__}: {e})")
        return False


def derive(s: dict, rules: dict) -> dict:
    """Derive the tier. The record's own classification is never read here."""
    ns = namespace(s)

    for r in rules["step3_prohibited"]:
        if predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "unacceptable", "step4_match": None,
                    "provision": r["provision"], "via": "step3", "score": None}

    for r in rules["step4_high_risk"]:
        if predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "high", "step4_match": r["id"],
                    "provision": r["provision"], "via": "step4", "score": None}

    for r in rules["step_transparency"]:
        if r.get("tier_determinant") and predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "limited", "step4_match": None,
                    "provision": r["provision"], "via": "step_transparency",
                    "score": ns["score"]}

    if ns["score"] is not None:
        for th in rules["step5_scoring"]["thresholds"]:
            if ns["score"] >= th["min_score"]:
                return {"tier": th["suggests"], "step4_match": None, "provision": None,
                        "via": "step5", "score": ns["score"]}

    return {"tier": None, "step4_match": None, "provision": None,
            "via": "insufficient_information", "score": None}


def obligations(s: dict, tier, controls: dict) -> list[dict]:
    ns = namespace(s, tier=tier)
    out = []
    for c in controls["controls"]:
        if c.get("scope") == "organisation":
            continue
        if predicate(c.get("applies_when", "False"), ns, f"{s['id']} {c['id']}"):
            out.append(c)
    return out


def check_schema(syss: list[dict], schema: dict) -> None:
    try:
        import jsonschema
    except ImportError:
        WARN.append("jsonschema not installed - structural validation skipped (pip install jsonschema)")
        return
    for s in syss:
        rec = {k: v for k, v in s.items() if not k.startswith("__")}
        for err in sorted(jsonschema.Draft202012Validator(schema).iter_errors(rec),
                          key=lambda e: list(e.path)):
            FAIL.append(f"{s['__file']}: schema: {'/'.join(map(str, err.path)) or '(root)'}: {err.message}")


def check_docs(syss: list[dict]) -> None:
    inv = (ROOT / "artifacts/02-ai-inventory.md").read_text()
    rmap = (ROOT / "artifacts/01-risk-map.md").read_text()
    for s in syss:
        if s["id"] not in inv:
            FAIL.append(f"docs: {s['id']} is in data/ but not in artifacts/02-ai-inventory.md")
        tier = (s.get("classification") or {}).get("tier")
        if not tier:
            continue
        lines = [l for l in rmap.splitlines() if s["name"] in l and l.strip().startswith("|")]
        if not lines:
            FAIL.append(f"docs: {s['name']} has tier {tier} in data/ but no row in artifacts/01-risk-map.md")
        elif not any(tier.upper() in l.upper() for l in lines):
            FAIL.append(f"docs: {s['name']} is {tier} in data/ but the risk map rows do not say so")
    for found in set(re.findall(r"\bAI-\d{3}\b", inv)):
        if found not in {s["id"] for s in syss}:
            FAIL.append(f"docs: inventory mentions {found}, which has no record in data/systems/")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--obligations", metavar="AI-00N", help="print the obligation list for one system")
    args = ap.parse_args()

    rules = load("rules/classification.yaml")
    controls = load("rules/controls.yaml")
    schema = load("schema/system.schema.json")
    syss = systems()

    if args.obligations:
        s = next((x for x in syss if x["id"] == args.obligations), None)
        if not s:
            print(f"no such system: {args.obligations}", file=sys.stderr)
            return 2
        d = derive(s, rules)
        print(f"\n{s['id']} {s['name']}  ->  tier: {d['tier']}  (via {d['via']}"
              f"{', ' + d['provision'] if d['provision'] else ''})\n")
        impl = set((s.get("governance") or {}).get("controls_implemented") or [])
        part = set((s.get("governance") or {}).get("controls_partial") or [])
        for c in obligations(s, d["tier"], controls):
            mark = "[x]" if c["id"] in impl else "[~]" if c["id"] in part else "[ ]"
            print(f"  {mark} {c['id']}  {c['name']}")
            for r in c["refs"]:
                extra = f"  (if {r['applies_if']})" if r.get("applies_if") else ""
                print(f"         {r['framework']}: {r['provision']}{extra}")
        print()
        return 0

    print(f"{len(syss)} system records\n")
    check_schema(syss, schema)

    print("tier derivation (recorded classification hidden from the rules)")
    for s in syss:
        d = derive(s, rules)
        rec = (s.get("classification") or {}).get("tier")
        ok = d["tier"] == rec
        if not ok:
            FAIL.append(f"{s['id']}: rules derive {d['tier']!r} but the record says {rec!r}")
        rm = (s.get("classification") or {}).get("step4_match")
        if d["step4_match"] != rm:
            FAIL.append(f"{s['id']}: rules derive step4_match {d['step4_match']!r}, record says {rm!r}")
        print(f"  {'OK ' if ok else 'XX '} {s['id']} {s['name']:<22} {str(d['tier']):<12} via {d['via']}")

    gold = load("evals/gold/classification.yaml")
    print(f"\ngold set ({len(gold['cases'])} cases)")
    for case in gold["cases"]:
        s = next((x for x in syss if x["id"] == case["system"]), None)
        if not s:
            FAIL.append(f"{case['id']}: no record for {case['system']}")
            continue
        d = derive(s, rules)
        problems = []
        if d["tier"] != case["expected_tier"]:
            problems.append(f"tier {d['tier']!r} != {case['expected_tier']!r}")
        if d["step4_match"] != case["expected_step4_match"]:
            problems.append(f"step4 {d['step4_match']!r} != {case['expected_step4_match']!r}")
        if case.get("expected_provision") and d["provision"] != case["expected_provision"]:
            problems.append(f"provision {d['provision']!r} != {case['expected_provision']!r}")
        if case.get("expected_score") is not None and d["score"] != case["expected_score"]:
            problems.append(f"score {d['score']!r} != {case['expected_score']!r}")
        if problems:
            FAIL.append(f"{case['id']} ({case['system']}): " + "; ".join(problems))
        print(f"  {'PASS' if not problems else 'FAIL'} {case['id']}  {case['system']}  "
              f"{case['expected_tier']}")

    print("\ncontrol coverage")
    for s in syss:
        d = derive(s, rules)
        obl = obligations(s, d["tier"], controls)
        impl = set((s.get("governance") or {}).get("controls_implemented") or [])
        part = set((s.get("governance") or {}).get("controls_partial") or [])
        ids = {c["id"] for c in obl}
        for cid in impl | part:
            if cid not in ids:
                WARN.append(f"{s['id']}: control {cid} recorded but not applicable by the rules")
        print(f"  {s['id']} {s['name']:<22} {len(impl)} implemented, {len(part)} partial, "
              f"of {len(ids)} applicable")

    check_docs(syss)

    print()
    for w in WARN:
        print(f"WARN  {w}")
    for f in FAIL:
        print(f"FAIL  {f}")
    if FAIL:
        print(f"\n{len(FAIL)} failure(s)")
        return 1
    print(f"all checks passed ({len(WARN)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
