"""Regression tests using only synthetic temporary article fixtures, not actual owner approvals."""
import copy,json,tempfile,unittest
from pathlib import Path
import editorial_gate as g
class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        self.id="fixture";self.lang="es"
        self.v={"source":"content/articles/es/fixture.md","title":"Fixture","hero":"/assets/articles/fixture/hero.webp","listing_cover":"/assets/articles/fixture/ref.webp","hero_alt":"Fixture","published":"2026-01-01","updated":"2026-01-01","slug":"fixture"}
        self.put(self.v["source"],"Synthetic text.\n");self.put(self.v["hero"][1:],b"synthetic hero");self.put(self.v["listing_cover"][1:],b"synthetic ref")
        self.path="editorial/reports/five-skills/fixture/es.json"
        checks={k:"passed" for k in ("seo_review","punctuation_review","redundancy_review","editorial_readthrough","idiomatic_spanish_review")}
        self.report={"article_id":self.id,"language":self.lang,"profile":"thought-leadership","status":"reviewed_with_accepted_variances","content_digest":g.content_digest(self.root,self.v),"skills":{n:{"scope":"contextual_bounded","skill_sha256":"a"*64,"contribution":"Synthetic test only"} for n in g.SKILLS},"checks":checks,"limitations":["Synthetic test"],"owner_variance_acceptance":{"test":True}}
        self.v["editorial"]={"profile":"thought-leadership","method":"five-skills-v1","five_skills":{"report":self.path},**checks,"human_approval":{"status":"pending"}}
        self.refresh_report()
    def put(self,rel,text):
        p=self.root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(text if isinstance(text,bytes) else text.encode("utf8"))
    def refresh_report(self):
        self.put(self.path,json.dumps(self.report));self.v["editorial"]["five_skills"]["report_sha256"]=g.file_digest(self.root,self.path,text=True)
    def validate(self,**kw):g.validate(self.root,self.id,self.lang,self.v,**kw)
    def approve_fixture(self):
        self.v["editorial"]["human_approval"]={"status":"approved","reviewed_by":"Franklin Rodriguez","approved_at":"2026-01-01","content_sha256":g.approval_digest(self.root,self.v)}
    def rejects(self,**kw):
        with self.assertRaises(g.EditorialGateError):self.validate(**kw)
    def test_pending_review_allowed(self):self.validate(review_pending=True)
    def test_pending_publication_rejected(self):self.rejects()
    def test_approved_fixture(self):self.approve_fixture();self.validate()
    def test_modified_source(self):self.approve_fixture();self.put(self.v["source"],"Changed.");self.rejects()
    def test_modified_art(self):self.approve_fixture();self.put(self.v["hero"][1:],b"changed");self.rejects()
    def test_modified_metadata(self):self.approve_fixture();self.v["title"]="Changed";self.rejects()
    def test_modified_report(self):self.approve_fixture();self.put(self.path,"{}");self.rejects()
    def test_missing_skill(self):
        self.report["skills"].pop("hypnotic-copy");self.refresh_report();self.rejects(review_pending=True)
    def test_unaccepted_variance(self):
        self.report.pop("owner_variance_acceptance");self.refresh_report();self.rejects(review_pending=True)
    def test_faked_complete_status(self):
        self.report["status"]="reviewed";self.refresh_report();self.rejects(review_pending=True)
    def test_stale_approval_even_review_mode(self):
        self.approve_fixture();self.v["editorial"]["human_approval"]["content_sha256"]="0"*64;self.rejects(review_pending=True)
    def test_legacy_unknown(self):
        self.v["editorial"].pop("method");self.put("data/editorial-legacy-baseline.json",'{"versions":{}}');self.rejects()
    def test_legacy_exact_and_changed(self):
        self.put("editorial/old.md","Historical fixture")
        self.v["editorial"]={"profile":"thought-leadership","desire_driven_copy":{"status":"passed","report":"editorial/old.md","full_report":"editorial/old.md"},"seo_review":"passed","punctuation_review":"passed","human_read_aloud_review":"passed","human_approval":"approved"}
        self.put("data/editorial-legacy-baseline.json",json.dumps({"versions":{"fixture/es":g.legacy_digest(self.root,self.v)}}))
        self.validate();self.put(self.v["source"],"New revision");self.rejects()
    def test_line_endings_portable(self):
        original=g.content_digest(self.root,self.v);self.put(self.v["source"],b"Synthetic text.\r\n");self.assertEqual(original,g.content_digest(self.root,self.v))
if __name__=="__main__":unittest.main(verbosity=2)
