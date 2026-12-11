"""Version-bound editorial release gate, shared by build and independent validators."""
from __future__ import annotations
import hashlib,json,re
from datetime import date
from pathlib import Path
SKILLS={"professional-writing-engineering","nlp-language-engineering","hypnotic-copy","revenue-marketing","seo-ai-discoverability"}
class EditorialGateError(ValueError): pass
def require(ok,message):
    if not ok: raise EditorialGateError(message)
def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")).hexdigest()
def file_digest(root,rel,*,text=False):
    require(isinstance(rel,str) and rel and not rel.startswith(("/","\\")) and "\\" not in rel,"Invalid evidence path")
    p=root/rel
    require(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root.resolve()),"Missing or unsafe file: "+rel)
    return hashlib.sha256(p.read_text(encoding="utf-8").encode("utf-8") if text else p.read_bytes()).hexdigest()
def content_digest(root,version):
    metadata={k:v for k,v in version.items() if k!="editorial"}
    assets={}
    for key in ("hero","listing_cover"):
        path=version.get(key)
        if path:
            require(path.startswith("/assets/articles/"),"Invalid article artwork path")
            assets[key]=file_digest(root,path[1:])
    source=version["source"]
    require(source.startswith("content/articles/") and source.endswith(".md"),"Invalid article source")
    return digest({"metadata":metadata,"source_sha256":file_digest(root,source,text=True),"artwork":assets})
def approval_digest(root,version):
    editorial={k:v for k,v in version["editorial"].items() if k!="human_approval"}
    return digest({"content":content_digest(root,version),"editorial":editorial})
def legacy_digest(root,version):
    return digest({"content":content_digest(root,version),"editorial":version["editorial"]})
def validate(root,article_id,lang,version,*,review_pending=False):
    label=article_id+"/"+lang
    e=version.get("editorial") or {}
    require(e.get("profile")=="thought-leadership",label+": required thought-leadership profile")
    method=e.get("method")
    if method is None:
        # Grandfather only immutable, previously published language versions.
        registry=json.loads((root/"data/editorial-legacy-baseline.json").read_text(encoding="utf-8"))
        require(registry.get("versions",{}).get(label)==legacy_digest(root,version),label+": new/changed content requires five-skills-v1")
        ddc=e.get("desire_driven_copy") or {}
        require(ddc.get("status")=="passed",label+": historical DDC approval missing")
        for key in ("report","full_report"):file_digest(root,ddc.get(key),text=True)
        for key in ("seo_review","punctuation_review","human_read_aloud_review"):require(e.get(key)=="passed",label+": "+key+" must pass")
        require(e.get("human_approval")=="approved",label+": historical human approval missing")
        return
    require(method=="five-skills-v1",label+": unsupported editorial method")
    fs=e.get("five_skills") or {}
    path="editorial/reports/five-skills/"+article_id+"/"+lang+".json"
    require(fs.get("report")==path,label+": exact evidence path required")
    require(fs.get("report_sha256")==file_digest(root,path,text=True),label+": evidence digest mismatch")
    report=json.loads((root/path).read_text(encoding="utf-8"))
    require(report.get("article_id")==article_id and report.get("language")==lang,label+": report identity mismatch")
    require(report.get("content_digest")==content_digest(root,version),label+": source, metadata or artwork changed since review")
    require(report.get("profile")=="thought-leadership" and report.get("status") in ("reviewed","reviewed_with_accepted_variances"),label+": invalid review status")
    skills=report.get("skills") or {}
    require(set(skills)==SKILLS,label+": all five skill records required")
    for name,record in skills.items():
        require(record.get("scope") in ("native_complete","contextual_bounded","technical_validated") and re.fullmatch(r"[0-9a-f]{64}",record.get("skill_sha256","")) and isinstance(record.get("contribution"),str) and bool(record["contribution"].strip()),label+": invalid contribution for "+name)
    require(report.get("status")!="reviewed" or all(x["scope"]!="contextual_bounded" for x in skills.values()),label+": bounded review must disclose variances")
    if report["status"]=="reviewed_with_accepted_variances":
        require(bool(report.get("limitations")) and bool(report.get("owner_variance_acceptance")),label+": accepted variances must be recorded")
    for key in ("seo_review","punctuation_review","redundancy_review","editorial_readthrough"):
        require(e.get(key)=="passed" and report.get("checks",{}).get(key)=="passed",label+": "+key+" must pass")
    if lang=="es":require(e.get("idiomatic_spanish_review")=="passed" and report.get("checks",{}).get("idiomatic_spanish_review")=="passed",label+": Spanish idiom review required")
    human=e.get("human_approval") or {}
    require(isinstance(human,dict),label+": version-bound human approval required")
    if review_pending and human=={"status":"pending"}:return
    require(human.get("status")=="approved",label+": human approval pending; do not publish")
    require(human.get("reviewed_by")=="Franklin Rodriguez" and human.get("content_sha256")==approval_digest(root,version),label+": stale or missing human approval")
    try:date.fromisoformat(human.get("approved_at",""))
    except (TypeError,ValueError):raise EditorialGateError(label+": invalid approval date")
