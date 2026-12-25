import unittest
from test_service_intake import IntakeTests
from opportunities import opportunities
class OpportunityTests(unittest.TestCase):
    def test_catalog(self):
        i=IntakeTests().fixture()
        t=dict(operation="inspect",owner_role="owner",artifact="record",acceptance="review",prerequisites=[])
        tasks={"A":t,"B":dict(t,prerequisites=["A"])}
        mapping={"A":{"common_requirements":["CR-01"]},"B":{"common_requirements":["CR-06"]}}
        r=opportunities(i,[],tasks,mapping,dict.fromkeys(tasks,"APPLICABLE"))
        self.assertEqual([x["task_id"] for x in r["tasks"]],["A","B"])
        self.assertEqual(r["tasks"][1]["priority"],"P0")
        self.assertFalse(r["implementation_authorized"])
        self.assertIn("CR-02",r["unmapped_requirements"])
        tasks["A"]=dict(t,prerequisites=["B"])
        with self.assertRaises(ValueError):opportunities(i,[],tasks,mapping,dict.fromkeys(tasks,"APPLICABLE"))
        tasks["A"]=dict(t,prerequisites=["missing"])
        with self.assertRaises(ValueError):opportunities(i,[],tasks,mapping,dict.fromkeys(tasks,"APPLICABLE"))
    def test_unverified_pass(self):
        i=IntakeTests().fixture()
        p=i["profile"]
        row=dict(requirement="CR-01",scope_id=i["scope_id"],capability_id=p["id"],revision=p["revision"],verdict="PASS",evidence_ref="unverified",finding="declared")
        t=dict(operation="inspect",owner_role="owner",artifact="record",acceptance="review",prerequisites=[])
        r=opportunities(i,[row],{"A":t},{"A":{"common_requirements":["CR-01","CR-06"]}},{"A":"APPLICABLE"})
        self.assertEqual(r["tasks"][0]["required_actions"],{"CR-01":"VERIFY_DECLARATION","CR-06":"COLLECT_EVIDENCE"})
        self.assertFalse(r["implementation_authorized"])
    def test_scope(self):
        i=IntakeTests().fixture()
        t=dict(operation="inspect",owner_role="owner",artifact="record",acceptance="review",prerequisites=[])
        tasks={"A":t,"B":dict(t,prerequisites=["A"])}
        m=dict.fromkeys(tasks,{"common_requirements":["CR-01"]})
        self.assertEqual(opportunities(i,[],tasks,m)["tasks"],[])
        self.assertEqual([x["task_id"] for x in opportunities(i,[],tasks,m,{"A":"APPLICABLE","B":"EXCLUDED"})["tasks"]],["A"])
        with self.assertRaises(ValueError):opportunities(i,[],tasks,m,{"A":"UNKNOWN","B":"APPLICABLE"})
        with self.assertRaises(ValueError):opportunities(i,[],tasks,m,{"A":"APPLICABLE"})
if __name__=="__main__":unittest.main()
