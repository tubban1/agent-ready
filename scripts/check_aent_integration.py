"""Synthetic scope declarations against a pinned, real AEnt catalog."""
import json,sys
from pathlib import Path
from test_service_intake import IntakeTests
from opportunities import opportunities

p=Path(sys.argv[1])/"runtime/workbench"
tasks=json.loads((p/"tasks.json").read_text(encoding="utf-8"))
mapping=json.loads((p/"common-task-map.json").read_text(encoding="utf-8"))["mapping"]
assert len(tasks)==30 and set(tasks)==set(mapping)
cases={
    "opc":({"ORG-T01"},"Owner responsibility for invoice review; RFQ-specific work not established"),
    "sme":({"ORG-T01","ORG-T02","OPS-T01"},"Role inventory and order workflow baseline"),
    "manufacturing":({"ORG-T01","ORG-T02","ORG-T03","OPS-T01","OPS-T02","KNW-T01","KNW-T02"},"Synthetic RFQ workflow, rules and authorization design"),
}
for name,(expected,reason) in cases.items():
    i=IntakeTests().fixture(name)
    rows={k:dict(status="APPLICABLE" if k in expected else "UNKNOWN",reason=reason if k in expected else "Applicability not established",evidence_ref="synthetic-case:"+name if k in expected else None,scope_id=i["scope_id"],capability_id=i["profile"]["id"],revision=i["profile"]["revision"]) for k in tasks}
    r=opportunities(i,[],tasks,mapping,rows)
    ids=[t["task_id"] for t in r["tasks"]]
    assert set(ids)==expected and len(ids)==len(expected)
    assert all(ids.index(d)<ids.index(t["task_id"]) for t in r["tasks"] for d in t["prerequisites"])
    assert not r["implementation_authorized"] and not r["applicability_verified"]
    assert len(r["pending_task_review"])==30-len(expected)
    print(name,ids,"pending",len(r["pending_task_review"]))
