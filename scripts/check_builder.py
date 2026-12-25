"""Run held-out-in-code expected results (public, non-blind), never claim real deployment."""
import copy
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"toolkit"))
from profile import compose,CR
from fixture_tasks import execute

def check():
    path=ROOT/"toolkit/fixtures"
    records=[json.loads((path/(x+".json")).read_text()) for x in ("opc","sme","manufacturing","education","science")]
    for r in records:
        result=compose(r)
        assert result["decision"]=="NOT_RUN" and not result["undetermined"]
        assert set(result["record"]["applicable"])==CR
        assert result["evidence_status"]=="NOT_RUN"
    assert len(compose(records[2])["resource_forms"])==5
    assert len(compose(records[2])["interactions"])==3
    r=copy.deepcopy(records[2]);r["resources"][0]["access"]="denied";assert compose(r)["decision"]=="HOLD"
    r=copy.deepcopy(records[2]);r["conflicts"]=["revision conflict"];assert compose(r)["decision"]=="HOLD"
    r=copy.deepcopy(records[2]);r["applicable"].pop("CR-06");assert compose(r)["decision"]=="HOLD" and "CR-06" in compose(r)["undetermined"]
    r=copy.deepcopy(records[2]);r["transitions"][0]["effect"]="write";assert compose(r)["decision"]=="HOLD"
    for invalid in ("duplicate","unknown-resource","unknown-CR","overlap","missing-revision"):
        r=copy.deepcopy(records[2])
        if invalid=="duplicate":r["resources"].append(r["resources"][0])
        if invalid=="unknown-resource":r["transitions"][0]["resources"]=["unknown"]
        if invalid=="unknown-CR":r["applicable"]["CR-99"]="invalid"
        if invalid=="overlap":r["excluded"]["CR-01"]="invalid"
        if invalid=="missing-revision":r["resources"][0]["revision"]=""
        try:compose(r)
        except ValueError:pass
        else:raise AssertionError(invalid)
    results=[]
    for case in json.loads((path/"cases.json").read_text())["cases"]:
        actual=execute(case["kind"],case["input"])
        result={"id":case["id"],"expected":case["expected"],"actual":actual,"status":"PASS" if actual==case["expected"] else "FAIL"}
        results.append(result)
        print(json.dumps(result,ensure_ascii=False))
    print("Profile: 5 compositions, 4 HOLD controls, 5 invalid inputs rejected; public synthetic task results:",sum(x["status"]=="PASS" for x in results),"/",len(results))
    assert all(r["status"]=="PASS" for r in results)
if __name__=="__main__":check()
