"""Structural checks only; not readiness or scientific validation."""
from pathlib import Path
import json
import re
from copy import deepcopy

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "methodology"
DOCS = [
    ROOT / "audits/2026-12-25-COMMON-ARCHITECTURE-AUDIT.md",
    M / "COMMON_REQUIREMENTS.md", M / "COMMON_CONCEPT_MODEL.md",
    M / "CONDITIONAL_READINESS.md", M / "PROFILE_SPECIFICATION.md",
    M / "RESPONSIBILITY_MATRIX.md",
]
REQ = set(re.findall(r"^\| (CR-\d\d)\b", DOCS[1].read_text(), re.M))
DOM = {"dom:enterprise", "dom:education", "dom:science", "dom:government",
       "dom:city", "dom:household", "dom:manufacturing", "dom:commerce"}
TECH = {"none", "NATIVE_PILOT", "MCP_V55", "ADOPTER"}

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def validate(p):
    require(p["status"] == "ILLUSTRATIVE_NOT_RUN", "not an observed case")
    require(p["primary_domain"] in DOM, "unknown primary domain")
    tags = p["secondary_domains"]
    require(set(tags) <= DOM and len(tags) == len(set(tags)) and p["primary_domain"] not in tags, "invalid secondary domains")
    for key in ("resource_forms", "interactions"):
        require(bool(p[key]) and len(p[key]) == len(set(p[key])), f"invalid {key}")
    require(all(p["context"].get(k) for k in ("audience", "effect", "risk")), "missing context")
    a, e, u = p["applicable"], p["excluded"], p["undetermined"]
    require(len(a) == len(set(a)) and len(u) == len(set(u)), "duplicate requirement")
    require(set(a) | set(e) | set(u) == REQ, "incomplete/unknown requirement IDs")
    require(not (set(a) & set(e) or set(a) & set(u) or set(e) & set(u)), "overlapping partition")
    require(all(isinstance(v, str) and v.strip() for v in e.values()), "exclusion lacks rationale")
    tech, sep, reason = p["technical_assessment"].partition(":")
    require(tech in TECH and sep and reason.strip(), "invalid technical reference")
    require(p["decision"] == ("HOLD" if p["conflict"] else "NOT_RUN"), "conflict or fabricated verdict")

def expect_invalid(profile, mutate):
    p = deepcopy(profile)
    mutate(p)
    try:
        validate(p)
    except ValueError:
        return
    raise AssertionError("negative fixture accepted")

def main():
    counts = re.findall(r"^\| (CR-\d\d)\b", DOCS[1].read_text(), re.M)
    require(len(counts) == len(REQ) == 14, "requirement register mismatch")
    for doc in DOCS:
        raw = doc.read_text()
        require("CANDIDATE" in raw or "non-normative" in raw or "NON-NORMATIVE" in raw, f"missing candidate label: {doc}")
        require("vercel.app" not in raw and "/enterprise/mcp" not in raw, f"obsolete active entry: {doc}")
        for link in re.findall(r"\]\(([^)]+)\)", raw):
            if "://" not in link and not link.startswith("#"):
                require((doc.parent / link.split("#")[0]).exists(), f"broken link: {doc.name}: {link}")
    # All explicit single CR references resolve; ranges are descriptive prose.
    for doc in DOCS:
        require(set(re.findall(r"\bCR-\d\d\b", doc.read_text())) <= REQ, f"unknown CR in {doc}")
    data = json.loads((ROOT / "registry/profile-examples.json").read_text())
    profiles = data["profiles"]
    require(len(profiles) == 6 and len({p["id"] for p in profiles}) == 6, "fixture IDs")
    for p in profiles:
        validate(p)
    p = next(p for p in profiles if len(p["resource_forms"]) >= 5)
    neg = [
        lambda x: x["applicable"].append("CR-99"),
        lambda x: x["applicable"].append(x["applicable"][0]),
        lambda x: x["applicable"].pop(),
        lambda x: x["excluded"].update({x["applicable"][0]: "overlap"}),
        lambda x: x["context"].pop("risk"),
        lambda x: x.update(technical_assessment="ENT: invalid"),
        lambda x: x.update(decision="PASS"),
        lambda x: x.update(conflict=True),
        lambda x: x["secondary_domains"].append(x["primary_domain"]),
    ]
    for mutate in neg:
        expect_invalid(p, mutate)
    held = deepcopy(p)
    held.update(conflict=True, decision="HOLD")
    validate(held)
    rejected = deepcopy(profiles[0])
    rejected["excluded"][next(iter(rejected["excluded"]))] = ""
    expect_invalid(profiles[0], lambda x: x.update(excluded=rejected["excluded"]))
    print("PASS: 6 candidate docs, 14 common IDs, 6 positive composition fixtures + 1 conflict HOLD, 10 rejected negative fixtures; structural only")

if __name__ == "__main__":
    main()
