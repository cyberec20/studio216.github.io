"""Record the owner's explicit approval of the exact revisions listed in a review manifest.
Never commits, pushes, or claims a human read-aloud test. Run only after reviewing the final artifacts."""
import argparse,json,hashlib
from pathlib import Path
from datetime import date
from editorial_gate import validate,approval_digest
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",required=True,type=Path)
    p.add_argument("--accept-sha256",help="Exact SHA256 of reviewed manifest; supplying it is the owner's approval.")
    a=p.parse_args()
    raw=a.manifest.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    m=json.loads(raw)
    if m.get("status")!="pending" or not isinstance(m.get("versions"),list) or not m["versions"]:raise ValueError("Invalid approval manifest")
    staged={};seen=set()
    for row in m["versions"]:
        aid,l=row["article_id"],row["language"]
        if not aid or "/" in aid or "\\" in aid or l not in ("es","en") or (aid,l) in seen:raise ValueError("Invalid version identity")
        seen.add((aid,l))
        f=ROOT/"content/articles/meta"/(aid+".json")
        j=staged.setdefault(f,json.loads(f.read_text(encoding="utf8")))
        if j["id"]!=aid or j["status"]!="published":raise ValueError("Article is not a published-intent revision")
        v=j["versions"][l];e=v["editorial"]
        validate(ROOT,aid,l,v,review_pending=True)
        if e.get("method")!="five-skills-v1" or e.get("human_approval")!={"status":"pending"} or approval_digest(ROOT,v)!=row["version_sha256"]:raise ValueError("Version changed or already approved: "+aid+"/"+l)
        print(aid+"/"+l,row["version_sha256"])
        if a.accept_sha256:
            e["human_approval"]={"status":"approved","reviewed_by":"Franklin Rodriguez","approved_at":date.today().isoformat(),"content_sha256":row["version_sha256"],"manifest_sha256":sha}
            validate(ROOT,aid,l,v)
    print("Manifest SHA256:",sha)
    if not a.accept_sha256:
        print("CHECK ONLY — no files changed. Review the exact final pages before recording approval.")
        return
    if a.accept_sha256!=sha:raise ValueError("Manifest SHA256 does not match explicit approval")
    # All entries validated before any change.
    for f,j in staged.items():
        tmp=f.with_suffix(".json.approval-tmp")
        if tmp.exists():raise ValueError("Existing temporary approval file: "+str(tmp))
        tmp.write_text(json.dumps(j,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
        tmp.replace(f)
    print("Owner approval recorded. Run strict build and validation. No commit, push or deployment.")
if __name__=="__main__":main()
