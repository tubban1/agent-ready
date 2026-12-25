import unittest
from test_service_intake import IntakeTests
from opportunities import opportunities
class OpportunityTests(unittest.TestCase):
    def test_catalog(self):
        i=IntakeTests().fixture()
        t=dict(operation="inspect",owner_role="owner",artifact="record",acceptance="review",prerequisites=[])
        tasks={"A":t,"B":dict(t,prerequisites=["A"])}
        mapping={"A":{"common_requirements":["CR-01"]},"B":{"common_requirements":["CR-06"]}}
        r=opportunities(i,[],tasks,mapping)
        self.assertEqual([x["task_id"] for x in r["tasks"]],["A","B"])
        self.assertEqual(r["tasks"][1]["priority"],"P0")
        self.assertFalse(r["implementation_authorized"])
        self.assertIn("CR-02",r["unmapped_requirements"])
        tasks["A"]=dict(t,prerequisites=["B"])
        with self.assertRaises(ValueError):opportunities(i,[],tasks,mapping)
        tasks["A"]=dict(t,prerequisites=["missing"])
        with self.assertRaises(ValueError):opportunities(i,[],tasks,mapping)
if __name__=="__main__":unittest.main()
