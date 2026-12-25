import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_service_intake import IntakeTests
from diagnosis_report import build_report

class ReportTests(unittest.TestCase):
    def fixture(self):
        return IntakeTests().fixture()
    def observation(self,r):
        return dict(requirement="CR-01",scope_id=r["scope_id"],capability_id=r["profile"]["id"],revision=r["profile"]["revision"],verdict="FAIL",evidence_ref="synthetic-evidence",finding="Observed gap")
    def test_empty(self):
        r=build_report(self.fixture(),[])
        self.assertEqual(len(r["findings"]),14)
        self.assertTrue(all(x["declared_verdict"]=="UNKNOWN" for x in r["findings"]))
        self.assertEqual(r["decision"],"HOLD")
    def test_declaration(self):
        i=self.fixture();o=self.observation(i);r=build_report(i,[o])
        self.assertEqual(r["findings"][0]["declared_verdict"],"FAIL")
        self.assertFalse(r["findings"][0]["verified"])
        self.assertFalse(r["implementation_authorized"])
        self.assertEqual(r["input_sha256"],build_report(i,[o])["input_sha256"])
    def test_invalid(self):
        i=self.fixture()
        for key,value in (("scope_id","other"),("revision","other"),("capability_id","other"),("evidence_ref",None),("requirement","CR-99")):
            o=self.observation(i);o[key]=value
            with self.assertRaises(ValueError):build_report(i,[o])
        o=self.observation(i)
        with self.assertRaises(ValueError):build_report(i,[o,o])
if __name__=="__main__":unittest.main()
