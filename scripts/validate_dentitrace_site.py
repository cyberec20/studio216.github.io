#!/usr/bin/env python3
"""Gate the public DentiTrace pre-launch site against locked, current FAQ and commercial content."""
from __future__ import annotations
import argparse,hashlib,html,json,re,sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote

EXPECTED={
    "faq.html":(51,7,"320eb53593d47ec4a1888a9f970acb45114ee766d1e8e5aff5522120f2baf97f"),
    "pricing.html":(16,3,"3cdd51532fef3e14027b179649a19b180b9f8007f43cc00378df9598e5839dc2"),
}
# Exact SHA-256 checks retain the full current FAQ content and order.
# Updated to the current DentalChart v1.0 general 51 / pricing 16 entries.
PAGES=("index.html","es/index.html","faq.html","pricing.html","terms.html","privacy.html","refund-policy.html")
LEGAL_COUNTS={"terms.html":23,"privacy.html":16,"refund-policy.html":8}
CONTACT="dentitrace@studios216.com"
def tidy(text:str)->str:
    return re.sub(r"\s+"," ",html.unescape(text)).strip()
class Questions(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.group=False
        self.h2=False
        self.current_category=""
        self.details=False
        self.current_id=None
        self.summary=False
        self.answer=False
        self.q=[]
        self.a=[]
        self.category_buffer=[]
        self.records=[]
        self.categories=[]
    def handle_starttag(self,tag,attrs):
        data=dict(attrs)
        classes=set(data.get("class","").split())
        if tag=="section" and "faq-category" in classes:
            self.group=True
            self.current_category=""
        if self.group and tag=="h2":
            self.h2=True
            self.category_buffer=[]
        if self.group and tag=="details" and "faq" in classes:
            self.details=True
            self.current_id=(data.get("id","")).removeprefix("question-")
            self.q=[]
            self.a=[]
        if self.details and tag=="summary":
            self.summary=True
        if self.details and tag=="div" and "answer" in classes:
            self.answer=True
        if self.details and tag=="br":
            self.a.append(" ")
    def handle_endtag(self,tag):
        if tag=="h2" and self.h2:
            self.current_category=tidy("".join(self.category_buffer))
            self.categories.append(self.current_category)
            self.h2=False
        if tag=="summary" and self.summary:self.summary=False
        if tag=="div" and self.answer:self.answer=False
        if tag=="details" and self.details:
            self.records.append((self.current_category,self.current_id,tidy("".join(self.q)),tidy("".join(self.a)).replace("/dentitrace/refund-policy.html","/refund-policy")))
            self.details=False
        if tag=="section" and self.group:
            self.group=False
    def handle_data(self,data):
        if self.h2:self.category_buffer.append(data)
        if self.summary:self.q.append(data)
        if self.answer:self.a.append(data)
def assert_site(root:Path):
    site=root/"dentitrace"
    errors=[]
    def check(condition,description):
        if not condition:errors.append(description)
    for file in PAGES:
        p=site/file
        check(p.is_file(),f"Missing required page: {file}")
        if not p.is_file():continue
        content=p.read_text(encoding="utf-8")
        check(('name="robots" content="index,follow"' if file in ("index.html","es/index.html") else 'name="robots" content="noindex,follow"') in content,f"{file}: indexation policy mismatch")
        check(CONTACT in content,f"{file}: wrong or missing contact address")
        check(not re.search(r"(?i)\b(?:fastspring|lemon\s*squeezy|paddle)\b",content),f"{file}: named Merchant of Record must not appear in pre-launch copy")
        check("contact@studios216.com" not in content,f"{file}: old generic contact email present")
        check("{{" not in content,f"{file}: unresolved interpolation")
        check("/dentitrace<a " not in content,f"{file}: malformed refund-link replacement")
        if file!="terms.html":
            check(not re.search(r"(?i)\b(?:three\s*\(\s*3\s*\)|three|3)[\s-]+years?\b",content),
                  f"{file}: numerical Lifetime guarantee must remain in Terms only")
        check('href="/dentitrace/faq.html"' in content or file in ("faq.html","index.html","es/index.html"),f"{file}: general FAQ link missing")
        for url in re.findall(r'\b(?:href|src)="([^"]+)"',content):
            if not url.startswith("/dentitrace/"):continue
            uri=urlsplit(url)
            dest=root/unquote(uri.path).lstrip("/")
            if dest.is_dir():dest=dest/"index.html"
            check(dest.is_file(),f"{file}: broken local link {url}")
        if file in LEGAL_COUNTS:
            check(len(re.findall(r'class="legal-section"',content))==LEGAL_COUNTS[file],f"{file}: missing legal sections")
    for filename,(expected_questions,expected_categories,digest) in EXPECTED.items():
        page=site/filename
        if not page.is_file():continue
        parser=Questions()
        parser.feed(page.read_text("utf-8"))
        data=parser.records
        check(len(data)==expected_questions,f"{filename}: FAQ entries {len(data)} != {expected_questions}")
        check(len(parser.categories)==expected_categories,f"{filename}: categories {len(parser.categories)} != {expected_categories}")
        check(len({record[1] for record in data})==len(data),f"{filename}: duplicate keys")
        checksum=hashlib.sha256(json.dumps(data,ensure_ascii=False,separators=(",",":")).encode("utf-8")).hexdigest()
        check(checksum==digest,f"{filename}: FAQ content/order deviates from approved reference ({checksum})")

    main=(site/"index.html")
    if main.is_file():
        t=main.read_text("utf-8")
        check(not re.search(r'<details\b|id="faq"',t),"index.html: redundant FAQ section must remain off the conversion landing")
        check(not re.search(r'href="(?:/dentitrace/(?:faq|pricing|details)\.html|https://youtu\.be/)',t),"index.html: competing product destinations")
        check(len(re.findall(r'data-analytics-event="product_cta_click"',t))==4,"index.html: expected four tracked application CTAs")
        check(all(x in t for x in ("/dentitrace/terms.html","/dentitrace/privacy.html","/dentitrace/refund-policy.html")),"index.html: required legal links missing")
        check(all(x in t for x in ("interactive odontograms","treatment estimates","clinical forms","fictional demonstration cases")),"index.html: clinical capabilities absent")
        check(t.count('href="https://dentitrace.studios216.com/"') == 4,"index.html: primary and contextual application CTAs missing")
        check('href="/assets/css/course-landing.css"' in t,"index.html: shared landing visual system missing")
    spanish=site/"es/index.html"
    if main.is_file() and spanish.is_file():
        en=main.read_text("utf-8")
        es=spanish.read_text("utf-8")
        base="https://studios216.com/dentitrace/"
        for lang,t,url,other in (("en",en,base,"/dentitrace/es/"),("es",es,base+"es/","/dentitrace/")):
            check(f'<html lang="{lang}">' in t,f"{lang}: incorrect language")
            check(f'<link rel="canonical" href="{url}">' in t,f"{lang}: incorrect canonical")
            for code,target in (("en",base),("es",base+"es/"),("x-default",base)):
                check(f'<link rel="alternate" hreflang="{code}" href="{target}">' in t,f"{lang}: missing hreflang {code}")
            check(re.search(r'<a[^>]+href="'+re.escape(other)+r'"[^>]+hreflang=',t) is not None,f"{lang}: no visible language switch")
            check(t.count('href="https://dentitrace.studios216.com/"')==4,f"{lang}: CTA destination/count mismatch")
            check(len(re.findall(r'data-analytics-event="product_cta_click"',t))==4,f"{lang}: CTA event count mismatch")
            check(len(set(re.findall(r'data-analytics-placement="(dentitrace_'+lang+r'_[^"]+)"',t)))==4,f"{lang}: CTA placement mismatch")
        check(re.findall(r'<section\b[^>]*id="([^"]+)"',en)==re.findall(r'<section\b[^>]*id="([^"]+)"',es),"Spanish landing: section IDs differ")
        check(re.findall(r'<img\b[^>]*src="([^"]+)"',en)==re.findall(r'<img\b[^>]*src="([^"]+)"',es),"Spanish landing: image inventory differs")
        check(not re.search(r'<details\b|id="faq"|href="/dentitrace/(?:faq|pricing|details)\.html',es),"Spanish landing: competing product destinations")
        check(all(x in es for x in ("odontogramas interactivos","presupuestos de tratamiento","formularios cl\u00ednicos","casos ficticios de demostraci\u00f3n","hasta tres integrantes","no de edici\u00f3n simult\u00e1nea")),"Spanish landing: clinical capability or collaboration boundary missing")
        check(all(x in es for x in ("/dentitrace/terms.html","/dentitrace/privacy.html","/dentitrace/refund-policy.html")),"Spanish landing: legal links missing")
        check(base+"es/" in (root/"sitemap.xml").read_text("utf-8"),"Spanish landing: sitemap entry missing")
    pricing=(site/"pricing.html")
    if pricing.is_file():
        t=pricing.read_text("utf-8")
        for required in ("$37","$370","$999","Plus applicable taxes","/dentitrace/refund-policy.html"):
            check(required in t,f"pricing.html: missing required commercial detail {required}")
        check("https://studios216.com/dentitrace/pricing.html" in t,"pricing: canonical URL missing")
        check("minimum 3 years" not in t.lower() and "minimum of three years" not in t.lower() and "three (3) years" not in t.lower(),
              "pricing.html: product term guarantee unexpectedly surfaced outside Terms")
        check('href="/dentitrace/terms.html"' in t,
              "pricing.html: no link to applicable Terms and Conditions")
    manifest=Path(__file__).resolve().parents[1]/"data/public_site.json"
    if manifest.is_file():
        o=json.loads(manifest.read_text("utf-8"))
        check("dentitrace" in o.get("directories",[]),"publication whitelist missing DentiTrace")
    if errors:
        for error in errors:print("FAIL",error,file=sys.stderr)
        raise SystemExit(1)
    print(f"PASS DentiTrace FAQ {EXPECTED['faq.html'][0]} locked general + {EXPECTED['pricing.html'][0]} locked pricing; legal sections, contact, links and commercial copy ({root})")
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",default=".",help="repository or built-site root")
    opt=parser.parse_args()
    assert_site(Path(opt.root).resolve())
if __name__=="__main__":main()
