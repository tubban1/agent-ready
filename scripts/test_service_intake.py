import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"services"))
from intake import assess_intake

class IntakeTests(unittest.TestCase):
    def fixture(self,name="manufacturing"):
        return dict(organization_ref="synthetic-org",scope_id="scope-1",purpose="bounded task",baseline="manual",authorization_ref="synthetic-ref",unknowns=[],profile=json.loads((ROOT/"toolkit/fixtures"/(name+".json")).read_text()))
    def test_domains(self):
        for name in ("opc","sme","manufacturing","education","science"):
            with self.subTest(name=name):
                r=assess_intake(self.fixture(name))
                self.assertEqual(r["status"],"UNASSESSED")
                self.assertEqual(r["decision"],"REVIEW_REQUIRED")
                self.assertFalse(r["implementation_authorized"])
                self.assertFalse(r["authorization_verified"])
    def test_holds(self):
        for kind in ("auth","unknown","conflict","effect"):
            r=self.fixture()
            if kind=="auth":r["authorization_ref"]=None
            if kind=="unknown":r["unknowns"]=["baseline uncertain"]
            if kind=="conflict":r["profile"]["conflicts"]=["revision conflict"]
            if kind=="effect":r["profile"]["transitions"][0]["effect"]="write"
            self.assertEqual(assess_intake(r)["decision"],"HOLD")
    def test_invalid(self):
        for key in ("organization_ref","scope_id","purpose","baseline"):
            r=self.fixture();r[key]=""
            with self.assertRaises(ValueError):assess_intake(r)
        r=self.fixture();r["profile"]["owner"]=""
        with self.assertRaises(ValueError):assess_intake(r)
if __name__=="__main__":unittest.main()
