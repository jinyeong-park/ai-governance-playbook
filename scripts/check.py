#!/usr/bin/env python3
"""Consistency, rules, and regulatory-change checks for the data layer.

    python3 scripts/check.py                       full check
    python3 scripts/check.py --obligations AI-004  every control and provision binding one system
    python3 scripts/check.py --reach nyc_ll144     which systems a framework reaches
    python3 scripts/check.py --snapshot            freeze the current derivation as the baseline
    python3 scripts/check.py --impact              diff today's derivation against that baseline

Why --snapshot and --impact exist. When a law changes, the rules change, and
every classification derived under the old rules may now be wrong. That is not
a data defect, it is a re-review queue, and the two must not look the same:

    record status proposed/reviewed + tier mismatch  ->  data defect   (FAIL)
    record status approved         + tier mismatch  ->  re-review     (queue)
    derived_under behind the current rules          ->  stale         (queue)

--snapshot writes the baseline; after editing rules/, --impact names exactly
which systems and obligations moved. That is the mechanism a regulatory-watch
agent would drive later: it proposes the rules diff, --impact computes the
blast radius, a human approves the reclassification.

Expressions in rules/ are evaluated with no builtins against a fixed namespace.
Rule files are repository content, not untrusted input.
"""
from __future__ import annotations
import argparse, datetime, glob, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "data/derived-snapshot.yaml"
FAIL: list[str] = []
WARN: list[str] = []
QUEUE: list[str] = []


def load(p: str):
    with open(ROOT / p) as f:
        return yaml.safe_load(f) if str(p).endswith((".yaml", ".yml")) else json.load(f)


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
    states = s.get("us_states") or []

    def in_state(code: str) -> bool:
        return "*" in states or code in states

    return {
        "use_case": s.get("use_case"),
        "build_type": s.get("build_type"),
        "lifecycle_stage": s.get("lifecycle_stage"),
        "jurisdictions": s.get("jurisdictions") or [],
        "us_states": states,
        "in_state": in_state,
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
        FAIL.append(f"{where}: predicate failed: {expr!r} ({type(e).__name__}: {e})")
        return False


def derive(s: dict, rules: dict) -> dict:
    """Derive the tier. The record's own classification.tier is never read here."""
    ns = namespace(s)
    for r in rules["step3_prohibited"]:
        if predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "unacceptable", "step4_match": None, "provision": r["provision"],
                    "via": "step3", "score": None}
    for r in rules["step4_high_risk"]:
        if predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "high", "step4_match": r["id"], "provision": r["provision"],
                    "via": "step4", "score": None}
    for r in rules["step_transparency"]:
        if r.get("tier_determinant") and predicate(r["test"], ns, f"{s['id']} {r['id']}"):
            return {"tier": "limited", "step4_match": None, "provision": r["provision"],
                    "via": "step_transparency", "score": ns["score"]}
    if ns["score"] is not None:
        for th in rules["step5_scoring"]["thresholds"]:
            if ns["score"] >= th["min_score"]:
                return {"tier": th["suggests"], "step4_match": None, "provision": None,
                        "via": "step5", "score": ns["score"]}
    return {"tier": None, "step4_match": None, "provision": None,
            "via": "insufficient_information", "score": None}


def obligations(s: dict, tier, controls: dict) -> list[dict]:
    ns = namespace(s, tier=tier)
    return [c for c in controls["controls"]
            if c.get("scope") != "organisation"
            and predicate(c.get("applies_when", "False"), ns, f"{s['id']} {c['id']}")]


def current_versions(rules: dict, controls: dict, registry: dict) -> dict:
    return {"classification_rules": rules.get("version"),
            "controls": controls.get("version"),
            "frameworks": registry.get("version")}


# ------------------------------------------------------------------ checks
def check_schemas(syss: list[dict], registry: dict) -> None:
    try:
        import jsonschema
    except ImportError:
        WARN.append("jsonschema not installed - structural validation skipped")
        return
    sys_schema = load("schema/system.schema.json")
    fw_schema = load("schema/framework.schema.json")
    for s in syss:
        rec = {k: v for k, v in s.items() if not k.startswith("__")}
        for err in sorted(jsonschema.Draft202012Validator(sys_schema).iter_errors(rec),
                          key=lambda e: list(e.path)):
            FAIL.append(f"{s['__file']}: schema: {'/'.join(map(str, err.path)) or '(root)'}: {err.message}")
    for err in jsonschema.Draft202012Validator(fw_schema).iter_errors(registry):
        FAIL.append(f"rules/frameworks.yaml: schema: {'/'.join(map(str, err.path)) or '(root)'}: {err.message}")


def check_registry(controls: dict, rules: dict, registry: dict) -> None:
    known = {f["id"] for f in registry["frameworks"]}
    used = set()
    for c in controls["controls"]:
        for r in c.get("refs") or []:
            used.add(r["framework"])
    for fid in sorted(used - known):
        FAIL.append(f"rules/controls.yaml: framework id {fid!r} is not in the registry - "
                    f"a typo here is a silent compliance gap")
    for fid in sorted(known - used):
        WARN.append(f"framework {fid!r} is registered but no control references it")

    policy = registry["verification_policy"]["max_age_days"]
    never, stale = [], []
    today = datetime.date.today()
    for f in registry["frameworks"]:
        lv = f.get("last_verified")
        if not lv:
            never.append(f["id"]); continue
        try:
            age = (today - datetime.date.fromisoformat(str(lv))).days
        except ValueError:
            FAIL.append(f"rules/frameworks.yaml: {f['id']}: last_verified {lv!r} is not an ISO date"); continue
        if age > policy:
            stale.append(f"{f['id']} ({age}d)")
    if never:
        WARN.append(f"{len(never)} framework(s) never verified against a primary source: {', '.join(never)}")
    if stale:
        WARN.append(f"framework(s) past the {policy}-day verification policy: {', '.join(stale)}")

    if rules.get("framework") not in known:
        FAIL.append(f"rules/classification.yaml: framework {rules.get('framework')!r} not in the registry")


def check_vocabulary(rules: dict, controls: dict) -> None:
    """Every use_case a rule tests for must exist in the schema's enum.

    A rule that tests for a use_case the schema forbids can never fire. It
    reads as coverage and provides none. This was not hypothetical: all seven
    Art. 5 prohibition rules and two Annex III rules were unreachable this
    way, because the enum predated them. Nothing caught it, because the six
    records and five gold cases all used in-enum values - the dead rules were
    exactly the ones no record exercised.
    """
    enum = set(load("schema/system.schema.json")["properties"]["use_case"]["enum"])
    pattern = re.compile(r"use_case\s*(?:==|in)\s*\(?((?:'[^']*'(?:,\s*)?)+)\)?")

    def values(expr: str) -> set[str]:
        return set(re.findall(r"'([^']*)'", " ".join(pattern.findall(expr or ""))))

    used: set[str] = set()
    for group in ("step3_prohibited", "step4_high_risk", "step_transparency"):
        for r in rules.get(group, []):
            unreachable = values(r["test"]) - enum
            used |= values(r["test"])
            if unreachable:
                FAIL.append(
                    f"rules/classification.yaml: {r['id']} tests use_case "
                    f"{sorted(unreachable)}, which schema/system.schema.json forbids - "
                    f"this rule can never fire")
    for c in controls["controls"]:
        unreachable = values(c.get("applies_when", "")) - enum
        used |= values(c.get("applies_when", ""))
        if unreachable:
            FAIL.append(
                f"rules/controls.yaml: {c['id']} tests use_case {sorted(unreachable)}, "
                f"which schema/system.schema.json forbids - this control can never apply")

    for v in sorted(enum - used - {"other"}):
        WARN.append(f"use_case {v!r} is allowed by the schema but no rule reads it - "
                    f"a system registered under it gets no tier from step 3 or 4")


def check_docs(syss: list[dict]) -> None:
    inv = (ROOT / "artifacts/02-ai-inventory.md").read_text()
    rmap = (ROOT / "artifacts/01-risk-map.md").read_text()
    for s in syss:
        if s["id"] not in inv:
            FAIL.append(f"docs: {s['id']} is in data/ but not in artifacts/02-ai-inventory.md")
        tier = (s.get("classification") or {}).get("tier")
        if not tier:
            continue
        rows = [l for l in rmap.splitlines() if s["name"] in l and l.strip().startswith("|")]
        if not rows:
            FAIL.append(f"docs: {s['name']} is {tier} in data/ but has no row in artifacts/01-risk-map.md")
        elif not any(tier.upper() in l.upper() for l in rows):
            FAIL.append(f"docs: {s['name']} is {tier} in data/ but the risk map rows do not say so")
    for found in set(re.findall(r"\bAI-\d{3}\b", inv)):
        if found not in {s["id"] for s in syss}:
            FAIL.append(f"docs: inventory mentions {found}, which has no record in data/systems/")


# ------------------------------------------------------------------ modes
def mode_obligations(sid, syss, rules, controls) -> int:
    s = next((x for x in syss if x["id"] == sid), None)
    if not s:
        print(f"no such system: {sid}", file=sys.stderr); return 2
    d = derive(s, rules)
    prov = f", {d['provision']}" if d["provision"] else ""
    print(f"\n{s['id']} {s['name']}  ->  tier: {d['tier']}  (via {d['via']}{prov})\n")
    g = s.get("governance") or {}
    impl, part = set(g.get("controls_implemented") or []), set(g.get("controls_partial") or [])
    for c in obligations(s, d["tier"], controls):
        mark = "[x]" if c["id"] in impl else "[~]" if c["id"] in part else "[ ]"
        print(f"  {mark} {c['id']}  {c['name']}")
        for r in c["refs"]:
            extra = f"  (if {r['applies_if']})" if r.get("applies_if") else ""
            print(f"         {r['framework']}: {r['provision']}{extra}")
    print()
    return 0


def mode_reach(fid, syss, registry) -> int:
    f = next((x for x in registry["frameworks"] if x["id"] == fid), None)
    if not f:
        ids = ", ".join(x["id"] for x in registry["frameworks"])
        print(f"no such framework: {fid}\nregistered: {ids}", file=sys.stderr); return 2
    print(f"\n{f['id']}  {f['name']}")
    print(f"  instrument : {f.get('instrument')}")
    print(f"  type       : {f['type']} ({'binding' if f['binding'] else 'not binding'})")
    print(f"  authority  : {f.get('authority')}")
    print(f"  territory  : {f['territorial_scope']}")
    print(f"  subject    : {f.get('subject_matter_scope', 'True')}")
    print(f"  verified   : {f.get('last_verified') or 'NEVER - not checked against a primary source'}\n")
    for s in syss:
        ns = namespace(s)
        terr = predicate(f["territorial_scope"], ns, f"{f['id']} territory")
        subj = predicate(f.get("subject_matter_scope", "True"), ns, f"{f['id']} subject")
        if terr and subj:
            verdict, why = "REACHES     ", ""
        elif terr:
            verdict, why = "out of scope", "  (in territory; the law does not govern this use case)"
        elif subj:
            verdict, why = "out of scope", "  (governed use case; outside this territory)"
        else:
            verdict, why = "out of scope", ""
        print(f"  {verdict} {s['id']} {s['name']}{why}")
    print()
    return 0


def derivations(syss, rules, controls) -> dict:
    """What the rules currently derive. The comparable part of a snapshot.

    Deliberately excludes 'generated' and 'note': a baseline is a statement
    about derivations, not about the day it was written. Comparing whole files
    made the CI gate fail on the date rolling over, which is a false positive
    that would have fired every day.
    """
    out = {}
    for s in syss:
        d = derive(s, rules)
        out[s["id"]] = {
            "name": s["name"], "tier": d["tier"], "provision": d["provision"],
            "step4_match": d["step4_match"],
            "obligations": sorted(c["id"] for c in obligations(s, d["tier"], controls)),
        }
    return out


def mode_snapshot(syss, rules, controls, registry) -> int:
    snap = {
        "generated": datetime.date.today().isoformat(),
        "note": "Baseline for scripts/check.py --impact. Regenerate deliberately, "
                "after a rules change has been reviewed - not as part of a routine check.",
        "versions": current_versions(rules, controls, registry),
        "systems": derivations(syss, rules, controls),
    }
    with open(SNAPSHOT, "w") as f:
        yaml.safe_dump(snap, f, sort_keys=False, default_flow_style=False, width=100)
    print(f"baseline written: {SNAPSHOT.relative_to(ROOT)}")
    print(f"versions: {snap['versions']}")
    return 0


def mode_verify_snapshot(syss, rules, controls, registry) -> int:
    """Is the committed baseline still what the rules derive?

    For CI. Writes nothing and ignores the baseline's own date, so it fails
    only when a derivation actually moved - which is the thing worth failing
    on, because --impact diffs against this file and a stale baseline makes it
    report that nothing changed.
    """
    if not SNAPSHOT.exists():
        print("no baseline committed - run: python3 scripts/check.py --snapshot", file=sys.stderr)
        return 2
    snap = yaml.safe_load(SNAPSHOT.read_text())
    now, want = current_versions(rules, controls, registry), derivations(syss, rules, controls)
    problems = []

    if snap.get("versions") != now:
        problems.append(f"versions: baseline {snap.get('versions')} != current {now}")
    have = snap.get("systems") or {}
    for sid in sorted(set(have) | set(want)):
        if sid not in have:
            problems.append(f"{sid}: derived now, absent from the baseline")
        elif sid not in want:
            problems.append(f"{sid}: in the baseline, no record now")
        else:
            for field in ("tier", "provision", "step4_match", "obligations"):
                if have[sid].get(field) != want[sid].get(field):
                    problems.append(f"{sid}: {field}: baseline {have[sid].get(field)!r} "
                                    f"!= current {want[sid].get(field)!r}")

    if problems:
        print(f"baseline is stale ({SNAPSHOT.relative_to(ROOT)}):\n")
        for pr in problems:
            print(f"  {pr}")
        print("\nThe rules changed what they derive but the baseline was not regenerated,")
        print("so --impact would compare against a stale world and report no movement.")
        print("Run 'python3 scripts/check.py --impact' to review, then --snapshot to reset")
        print("(rules/CHANGELOG.md, steps 4-6).")
        return 1
    print(f"baseline current: {len(want)} system(s), versions {now}")
    return 0


def mode_impact(syss, rules, controls, registry) -> int:
    if not SNAPSHOT.exists():
        print("no baseline yet - run: python3 scripts/check.py --snapshot", file=sys.stderr)
        return 2
    snap = yaml.safe_load(SNAPSHOT.read_text())
    now = current_versions(rules, controls, registry)
    print(f"\nbaseline {snap['generated']}  versions {snap['versions']}")
    print(f"current                 versions {now}")
    if snap["versions"] == now:
        print("\nrules unchanged since the baseline.")
    changes = 0
    for s in syss:
        before = snap["systems"].get(s["id"])
        d = derive(s, rules)
        obl = sorted(c["id"] for c in obligations(s, d["tier"], controls))
        if before is None:
            print(f"\n  NEW       {s['id']} {s['name']}  ->  {d['tier']}  ({len(obl)} obligations)")
            changes += 1
            continue
        lines = []
        if before["tier"] != d["tier"]:
            lines.append(f"tier {before['tier']} -> {d['tier']}")
        if before.get("provision") != d["provision"]:
            lines.append(f"basis {before.get('provision')} -> {d['provision']}")
        added = [c for c in obl if c not in before["obligations"]]
        removed = [c for c in before["obligations"] if c not in obl]
        if added:
            lines.append("obligations added: " + ", ".join(added))
        if removed:
            lines.append("obligations removed: " + ", ".join(removed))
        if lines:
            changes += 1
            status = (s.get("classification") or {}).get("status")
            flag = "RE-REVIEW" if status == "approved" else "CHANGED  "
            print(f"\n  {flag} {s['id']} {s['name']}")
            for l in lines:
                print(f"            {l}")
            if status == "approved":
                print("            an approved classification moved - a human must re-approve it")
    for s in syss:
        du = (s.get("classification") or {}).get("derived_under") or {}
        if du and (du.get("classification_rules") != now["classification_rules"]
                   or du.get("frameworks") != now["frameworks"]):
            print(f"\n  STALE     {s['id']} {s['name']}  derived_under {du} is behind {now}")
            changes += 1
    print(f"\n{changes} system(s) affected\n")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--obligations", metavar="AI-00N")
    ap.add_argument("--reach", metavar="FRAMEWORK_ID")
    ap.add_argument("--snapshot", action="store_true")
    ap.add_argument("--verify-snapshot", action="store_true",
                    help="CI: fail if the committed baseline no longer matches the rules")
    ap.add_argument("--impact", action="store_true")
    args = ap.parse_args()

    rules = load("rules/classification.yaml")
    controls = load("rules/controls.yaml")
    registry = load("rules/frameworks.yaml")
    syss = systems()

    if args.obligations:
        return mode_obligations(args.obligations, syss, rules, controls)
    if args.reach:
        return mode_reach(args.reach, syss, registry)
    if args.snapshot:
        return mode_snapshot(syss, rules, controls, registry)
    if args.verify_snapshot:
        return mode_verify_snapshot(syss, rules, controls, registry)
    if args.impact:
        return mode_impact(syss, rules, controls, registry)

    now = current_versions(rules, controls, registry)
    print(f"{len(syss)} system records | rules {now}\n")
    check_schemas(syss, registry)
    check_registry(controls, rules, registry)
    check_vocabulary(rules, controls)

    print("tier derivation (the record's own classification is hidden from the rules)")
    for s in syss:
        d = derive(s, rules)
        cls = s.get("classification") or {}
        rec, status = cls.get("tier"), cls.get("status")
        ok = d["tier"] == rec
        if not ok:
            msg = (f"{s['id']}: rules derive {d['tier']!r}, record says {rec!r}")
            if status == "approved":
                QUEUE.append(msg + " - approved classification, needs human re-review (--impact)")
            else:
                FAIL.append(msg + f" - record is {status}, so this is a data defect")
        rm = cls.get("step4_match")
        if d["step4_match"] != rm:
            FAIL.append(f"{s['id']}: rules derive step4_match {d['step4_match']!r}, record says {rm!r}")
        du = cls.get("derived_under") or {}
        if du and (du.get("classification_rules") != now["classification_rules"]
                   or du.get("frameworks") != now["frameworks"]):
            QUEUE.append(f"{s['id']}: derived under {du}, rules are now "
                         f"{{'classification_rules': {now['classification_rules']!r}, "
                         f"'frameworks': {now['frameworks']!r}}} - re-derive and re-approve")
        print(f"  {'OK ' if ok else 'XX '} {s['id']} {s['name']:<22} {str(d['tier']):<12} via {d['via']}")

    gold = load("evals/gold/classification.yaml")
    print(f"\ngold set ({len(gold['cases'])} cases)")
    for case in gold["cases"]:
        if "facts" in case:
            # Inline hypothetical: the case carries its own record fragment.
            s = {"id": case["id"], "name": "(inline)", **case["facts"]}
        else:
            s = next((x for x in syss if x["id"] == case["system"]), None)
            if not s:
                FAIL.append(f"{case['id']}: no record for {case['system']}"); continue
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
        label = case.get("system") or f"inline:{case['facts']['use_case']}"
        print(f"  {'PASS' if not problems else 'FAIL'} {case['id']}  {label}  {case['expected_tier']}")

    print("\ncontrol coverage")
    for s in syss:
        d = derive(s, rules)
        obl = {c["id"] for c in obligations(s, d["tier"], controls)}
        g = s.get("governance") or {}
        impl, part = set(g.get("controls_implemented") or []), set(g.get("controls_partial") or [])
        for cid in impl | part:
            if cid not in obl:
                WARN.append(f"{s['id']}: control {cid} recorded but not applicable by the rules")
        print(f"  {s['id']} {s['name']:<22} {len(impl)} implemented, {len(part)} partial, of {len(obl)} applicable")

    check_docs(syss)

    print()
    for q in QUEUE:
        print(f"QUEUE {q}")
    for w in WARN:
        print(f"WARN  {w}")
    for f in FAIL:
        print(f"FAIL  {f}")
    if FAIL:
        print(f"\n{len(FAIL)} failure(s)")
        return 1
    print(f"\nall checks passed ({len(QUEUE)} queued for review, {len(WARN)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
