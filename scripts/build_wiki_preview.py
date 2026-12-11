"""Build a local-only, static DentiTrace wiki preview from canonical Markdown.

No publication hook, no public allowlist change, no private source imports.
Use the existing editorial Markdown dependency. Refuse a nonempty destination.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
from pathlib import Path
from string import Template
from urllib.parse import urlsplit, unquote

import markdown
from wiki_projects import PROJECTS, APPROVED_PROJECTS, WATTSWISE_CANDIDATE, check_projects
from wiki_locales import locales, prefix, shell, translate, switch

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "content/wiki/assets"
GROUPS = {"docs": "The Product", "decisions": "Product & Architecture Decisions",
          "engineering": "Engineering & AI Orchestration"}
ORDER = {"docs": ["product-overview", "getting-started", "clinical-care", "dental-chart",
                  "collaboration", "scheduling", "clinical-finances", "documents-and-history",
                  "clinic-and-account", "architecture", "trust-and-responsibilities",
                  "quality-and-evolution", "faq"],
         "decisions": ["index", "architecture-decisions", "clinical-design-decisions",
                       "commercial-design-decisions", "product-vision-and-scope", "evolution-and-tradeoffs"],
         "engineering": ["index", "structured-thinking-and-decision-making", "human-led-ai-development", "specification-driven-engineering",
                         "knowledge-and-context-management", "implementation-governance",
                         "verification-and-regression", "production-readiness", "case-studies"]}
WATTSWISE_ORDER = {'docs': ['product-overview', 'getting-started', 'power-and-current', 'voltage-drop', 'power-factor-correction', 'short-circuit', 'conductors', 'conduit-fill', 'energy-consumption', 'insulation-diagnostics', 'three-phase-imbalance', 'presets-and-units', 'projects-and-access', 'architecture', 'trust-and-responsibilities', 'quality-and-evolution', 'faq'], 'decisions': ['index', 'calculation-architecture', 'product-vision-and-scope', 'commercial-design-decisions', 'electrical-design-decisions', 'evolution-and-tradeoffs'], 'engineering': ['index', 'case-studies', 'human-led-ai-development', 'specification-and-scope', 'verification-and-regression']}

def project_source(project): return ROOT / "content/wiki" / project

def project_order(project): return ORDER if project=="dentitrace" else WATTSWISE_ORDER

def esc(s): return html.escape(str(s), quote=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def url(key, project="dentitrace", locale="en"):
    return prefix(locale)+project+"/" + (key[:-len("index.md")] if key.endswith("index.md") else key[:-3] + ".html")

def headings(tokens):
    for tok in tokens:
        yield {"id": tok["id"], "title": html.unescape(tok["name"]), "level": tok["level"]}
        yield from headings(tok["children"])

def rows(text, header):
    lines = text.splitlines()
    localized={"| Component | Responsibility":"| Componente | Responsabilidad","| Stage | Human responsibility":"| Etapa | Responsabilidad humana","| Period | Documented evolution":"| Período | Evolución documentada","| Measure | Reference v1.0.1":"| Medida | Referencia v1.0.1"}
    ix=next(i for i,line in enumerate(lines) if line.startswith(header) or line.startswith(localized.get(header,header)))
    result = []
    for line in lines[ix+2:]:
        if not line.startswith("|"): break
        result.append([v.strip() for v in line.strip().strip("|").split("|")])
    if not result: raise ValueError("Expected source table rows")
    return result

def load_documents(project="dentitrace", locale="en"):
    if project not in PROJECTS: raise ValueError("Unknown project")
    if locale not in locales(project): raise ValueError("Unregistered Wiki locale")
    SOURCE=project_source(project) if locale=="en" else ROOT/"content/wiki/locales"/locale/project
    reference=load_documents(project) if locale!="en" else None
    keys = ["index.md"] + [f"{g}/{n}.md" for g, names in project_order(project).items() for n in names]
    if set(keys) != {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*.md")}:
        raise ValueError("Wiki navigation and source inventory differ")
    docs = {}
    for key in keys:
        p = SOURCE/key
        if p.is_symlink() or not p.resolve().is_relative_to(SOURCE.resolve()):
            raise ValueError("Unsafe source path")
        raw = p.read_bytes()
        text = raw.decode("utf-8-sig")
        # Canonical documents are Markdown, not arbitrary executable HTML.
        if re.search(r"<\s*/?\s*[a-zA-Z][\w:-]*(?:\s|/?>)", text):
            raise ValueError(f"Raw HTML prohibited: {key}")
        toc_config={"permalink":False}
        if reference:
            original=reference[key]["headings"]
            anchors=iter([h["id"] for h in original])
            # The document identity and original anchor IDs are stable across languages.
            toc_config["slugify"]=lambda value,separator:next(anchors)
        md=markdown.Markdown(extensions=["tables","fenced_code","toc"],extension_configs={"toc":toc_config})
        body=md.convert(text)
        hs=list(headings(md.toc_tokens))
        if reference and [(h["id"],h["level"]) for h in hs]!=[(h["id"],h["level"]) for h in original]:
            raise ValueError("Translated heading identity mismatch: "+project+":"+key)
        if not hs or hs[0]["level"] != 1:
            raise ValueError(f"Missing page title: {key}")
        docs[key] = {"key": key, "project": project, "url": url(key,project,locale), "locale":locale, "title": hs[0]["title"], "headings": hs,
                     "text": text, "body": body, "sha256": sha(raw), "group": key.split("/")[0] if "/" in key else "home"}
    return docs

def rewrite_links(doc, docs):
    SOURCE=project_source(doc["project"])
    def replace(m):
        href = html.unescape(m.group(1))
        parsed = urlsplit(href)
        if parsed.scheme:
            allowed_install = doc["project"]=="wattswise" and href==PROJECTS["wattswise"]["install_url"]
            if parsed.scheme != "https" or (parsed.hostname not in {"studios216.com", "dentitrace.studios216.com"} and not allowed_install):
                raise ValueError("Unapproved external link")
            return m.group(0)
        if parsed.netloc or parsed.query: raise ValueError("Unexpected link")
        if not parsed.path:
            target = doc["key"]
        else:
            path = (SOURCE / doc["key"]).parent / unquote(parsed.path)
            target = path.resolve().relative_to(SOURCE.resolve()).as_posix()
        if target not in docs: raise ValueError(f"Unresolved link: {doc['key']} -> {target}")
        if parsed.fragment and parsed.fragment not in {h["id"] for h in docs[target]["headings"]}:
            raise ValueError("Unresolved section")
        return 'href="'+esc(docs[target]["url"]+("#"+parsed.fragment if parsed.fragment else ""))+'"'
    body = re.sub(r'href="([^"]+)"', replace, doc["body"])
    body = re.sub(r"<table>", '<div class="table-wrap" role="region" aria-label="Scrollable table" tabindex="0"><table>', body)
    body = body.replace("</table>", "</table></div>").replace("<th>", '<th scope="col">')
    body = re.sub(r'(<h[23] id="([^"]+)">)(.*?)(</h[23]>)',
                  lambda m:m[1]+m[3]+' <a class="permalink" aria-label="Permanent link to this section" href="#'+esc(m[2])+'">#</a>'+m[4],body)
    return body

def a(doc, label=None, current=False):
    return f'<a href="{esc(doc["url"])}"'+(' aria-current="page"' if current else '')+f'>{esc(label or doc["title"])}</a>'

def nav(docs, key):
    out = [a(docs["index.md"], "Overview", key=="index.md")]
    for group, title in GROUPS.items():
        out.append(f'<p class="group">{esc(title)}</p>')
        for k, doc in docs.items():
            if doc["group"] == group:
                out.append(a(doc, "Section overview" if k.endswith("/index.md") else None, key==k))
    return "".join(out)

def record_priority(docs):
    return json.loads((project_source(docs["index.md"]["project"])/"data/editorial-priority.json").read_text(encoding="utf8"))

def record_links(docs, kind):
    result = {}
    for key, doc in docs.items():
        for h in doc["headings"]:
            if re.match(rf"{kind}\d\d [\u2014\u2013-] ", h["title"]):
                ident=h["title"].split()[0]
                if ident in result: raise ValueError("Duplicate record "+ident)
                result[ident]=(doc["group"],key,h)
    priority=record_priority(docs)
    order=[i for ids in priority["decision_tiers"].values() for i in ids] if kind=="D" else priority["case_order"]
    if len(order)!=len(set(order)) or set(order)!=set(result):raise ValueError("Record priority inventory mismatch")
    return [result[i] for i in order]

def record_index(docs, kind):
    records = record_links(docs, kind)
    tiers=record_priority(docs)["decision_tiers"] if kind=="D" else {"Case studies in priority order":record_priority(docs)["case_order"]}
    byid={h["title"].split()[0]:(k,h) for _,k,h in records}
    btns='<button type="button" data-filter="all" aria-pressed="true">All</button>'
    sections=[]
    for n,(title,ids) in enumerate(tiers.items()):
        category="tier-"+str(n)
        if kind=="D":btns+=f'<button type="button" data-filter="{category}" aria-pressed="false">{esc(title)}</button>'
        links=[]
        for i in ids:
            k,h=byid[i]
            links.append(f'<a href="{esc(docs[k]["url"]+"#"+h["id"])}">{esc(h["title"])}</a>')
        sections.append(f'<div class="record-tier" data-category="{category}"><h3>{esc(title)}</h3><div class="record-grid">{"".join(links)}</div></div>')
    return f'<section class="panel" data-record-filter><h2>Explore {len(records)} {"decisions" if kind=="D" else "case studies"}</h2><p>Ordered by professional materiality; identifiers retain their original meaning.</p><div class="filterbar">{btns}</div>{"".join(sections)}</section>'

def featured(docs):
    sections=[]
    for kind,title in [("D","Featured strategic decisions"),("C","Featured engineering cases")]:
        links="".join(f'<a href="{esc(docs[k]["url"]+"#"+h["id"])}">{esc(h["title"])}</a>' for _,k,h in record_links(docs,kind)[:3])
        sections.append(f'<section class="panel"><h2>{title}</h2><div class="record-grid">{links}</div></section>')
    return "".join(sections)

def flow(title, entries, note):
    items = []
    for i, (name, description) in enumerate(entries):
        if i: items.append('<div class="arrow" aria-hidden="true">↓</div>')
        items.append(f'<details><summary>{esc(name)}</summary><p>{esc(description)}</p></details>')
    return f'<section class="panel"><h2>{esc(title)}</h2><p>Expand each step to explore its responsibility.</p><div class="flow">{"".join(items)}</div><p class="qualifier">{esc(note)}</p></section>'

def architecture(doc):
    items = rows(doc["text"], "| Component | Responsibility")
    def node(item):
        return f'<details><summary>{esc(item[0])}</summary><p>{esc(item[1])}</p></details>'
    # Two coordinating layers and a branching set of responsibilities, not a sequence of services.
    core = '<div class="flow core-flow">'+node(items[0])+'<div class="arrow" aria-hidden="true">&darr;</div>'+node(items[1])+'</div>'
    branches = '<div class="architecture-branches">'+''.join(node(item) for item in items[2:])+'</div>'
    return '<section class="panel"><h2>Explore the system components</h2><p>Expand a component to inspect its role.</p>'+core+'<div class="branch-label">Coordinated domain responsibilities</div>'+branches+'<p class="qualifier">Conceptual relationships, not an operational topology. The full explanation follows.</p></section>'

def methodology(doc):
    data = rows(doc["text"], "| Stage | Human responsibility")
    entries = [(r[0], f"Human: {r[1]} · AI-assisted: {r[2]} · Control: {r[3]}") for r in data]
    return flow("Explore human-led engineering", entries,
                "Retrospective synthesis of recorded practice; corrective iterations can return to earlier stages.")

def timeline(doc):
    data = rows(doc["text"], "| Period | Documented evolution")
    return '<section class="panel"><h2>Selected historical milestones</h2><ol class="timeline">'+''.join(f'<li><strong>{esc(r[0])}</strong><span>{esc(r[1])}</span></li>' for r in data)+'</ol></section>'

def chart(doc):
    data = rows(doc["text"], "| Measure | Reference v1.0.1")
    controls = '<button type="button" data-measure="all" aria-pressed="true">All metrics</button>'
    blocks = []
    for i, row in enumerate(data):
        name, before, after = row
        numbers = [int(re.sub(r"[^\d]", "", x)) for x in (before, after)]
        if min(numbers)<=0 or max(numbers)==0: raise ValueError("Invalid metric")
        controls += f'<button type="button" data-measure="m{i}" aria-pressed="false">{esc(name)}</button>'
        bars = ""
        for j, (label, value, display) in enumerate(zip(("v1.0.1","v1.0.2"),numbers,(before,after))):
            bars += f'<div class="bar-label"><span>{label}</span><strong>{esc(display)}</strong></div><div class="bar-track" aria-hidden="true"><div class="bar-fill {"candidate" if j else ""}" style="width:{100*value/max(numbers):.4f}%"></div></div>'
        blocks.append(f'<div class="chart-row" data-metric="m{i}"><strong>{esc(name)}</strong>{bars}<small>{(1-numbers[1]/numbers[0])*100:.1f}% reduction</small></div>')
    return '<section class="panel" data-chart><h2>Controlled browser comparison</h2><p>Mixed-dentition fallback · 300 ms simulated latency per request.</p><div class="chart-controls">'+controls+'</div>'+''.join(blocks)+'<p class="qualifier">One sample per scenario; synthetic records and compiled bundles. Each bar pair uses its own scale. Not a statistical production benchmark.</p></section>'

def hero(docs):
    info=PROJECTS[docs["index.md"]["project"]]
    cards = [("01","Use the product","Practical guides and tasks","docs/getting-started.md"),
             ("02","Understand the decisions","Design rationale and trade-offs","decisions/index.md"),
             ("03","Explore engineering evidence","Human direction, verification and cases","engineering/index.md")]
    return '<section class="hero"><p class="kicker">Project portfolio / '+esc(info["name"])+'</p><p class="lead">'+("Explore the released product, the choices behind it, and the human-led engineering process." if docs["index.md"]["project"]=="dentitrace" else "Explore the electrical calculation tools, the choices behind them, and the human-led engineering process.")+'</p><div class="perspectives">'+''.join(f'<a class="perspective" href="{esc(docs[k]["url"])}"><span class="number">{n}</span><strong>{esc(t)}</strong><small>{esc(s)}</small></a>' for n,t,s,k in cards)+'</div><div class="stats">'+''.join(f'<div><strong>{n}</strong><span>{esc(t)}</span></div>' for n,t in [(len(docs),"Documents"),(len(record_links(docs,"D")),"Design decisions"),(len(record_links(docs,"C")),"Case studies")])+'</div></section>'

def generate_project(dest, project, template, locale="en", variants=("en",)):
    info=PROJECTS[project]
    docs=load_documents(project,locale)
    footer_links="".join('<a href="'+esc(info["product_url"]+suffix)+'">'+esc(label)+'</a>' for label,suffix in info["footer"])
    search = []
    keys = list(docs)
    for i,(key,doc) in enumerate(docs.items()):
        hs=doc["headings"]
        body=rewrite_links(doc,docs)
        feature=""
        if key=="index.md":
            feature=hero(docs)
            body+=shell(featured(docs),locale)
        elif key=="decisions/index.md":feature=record_index(docs,"D")
        elif key=="engineering/index.md":feature=record_index(docs,"C")
        elif key=="docs/architecture.md":feature=architecture(doc)
        elif key=="engineering/human-led-ai-development.md":feature=methodology(doc)
        elif key=="decisions/evolution-and-tradeoffs.md":feature=timeline(doc)
        elif key=="engineering/case-studies.md" and project=="dentitrace":
            # The comparison belongs to C06, not to the first case on the page.
            anchor=next(h["id"] for h in hs if h["title"].startswith("C06 "))
            body,n=re.subn(r'(<h2 id="'+re.escape(anchor)+r'">.*?</h2>)',lambda m:m[1]+shell(chart(doc),locale),body,count=1)
            if n!=1:raise ValueError("Missing C06 chart anchor")
        # Insert after first H1, keeping a single page title.
        if feature:body=re.sub(r"(</h1>)",lambda m:m[1]+shell(feature,locale),body,count=1)
        breadcrumb=a(docs["index.md"],info["name"]+" Wiki")
        if doc["group"] in GROUPS:
            group=doc["group"]
            breadcrumb+=' <span aria-hidden="true">/</span> '
            breadcrumb+=a(docs[group+"/index.md"],GROUPS[group]) if group!="docs" and key!=group+"/index.md" else esc(GROUPS[group])
        toc="".join(f'<a class="{"sub" if h["level"]>2 else ""}" href="#{esc(h["id"])}">{esc(h["title"])}</a>' for h in hs[1:])
        pager='<nav class="pager" aria-label="Adjacent documents">'+(a(docs[keys[i-1]],"← "+docs[keys[i-1]]["title"]) if i else "<span></span>")+(a(docs[keys[i+1]],docs[keys[i+1]]["title"]+" →") if i+1<len(keys) else "")+"</nav>"
        template_text=template.template.replace('<html lang="en">','<html lang="'+locale+'">').replace('/wiki/$project/search-index.js',prefix(locale)+'$project/search-index.js')
        # Localize static template labels before adding already translated authored content.
        if locale!="en":
            template_text=shell(template_text,locale).replace("All rights reserved.","Todos los derechos reservados.")
        localized_template=Template(template_text)
        page=localized_template.substitute(title=esc(doc["title"]),description=esc(info["name"]+" project wiki: "+doc["title"]),project=project,project_name=esc(info["name"]),version=esc(translate(info["version"],locale)),preview_logo=esc(info["preview_logo"]),header_url=esc(info.get("install_url",info["product_url"])),header_label=esc(translate(info.get("install_label","Open "+info["name"]),locale)),footer_links=shell(footer_links,locale),navigation=shell(nav(docs,key),locale),breadcrumbs=shell(breadcrumb,locale),hero="",body=body,toc=toc,pager=shell(pager,locale))
        if locale!="en":
            page=page.replace('aria-label="Scrollable table"','aria-label="Tabla desplazable"').replace('aria-label="Permanent link to this section"','aria-label="Enlace permanente a esta sección"')
        page=page.replace("</nav></div></header>","</nav>"+switch(doc["url"],locale,variants)+"</div></header>",1)
        relative=doc["url"].lstrip("/")
        target=dest/relative
        if relative.endswith("/"):target=target/"index.html"
        target.parent.mkdir(parents=True,exist_ok=True);target.write_text(page,encoding="utf8",newline="\n")
        doc["render_sha256"]=sha(target.read_bytes())
        # Index each canonical section; headings are generated by the Markdown parser.
        chunks=re.split(r"(?m)^#{1,6}\s+.*$",doc["text"])[1:]
        if len(chunks)!=len(hs):raise ValueError(f"Heading inventory mismatch {key}")
        for h,chunk in zip(hs,chunks):
            search.append({"title":h["title"],"page":doc["title"],"text":h["title"]+" "+chunk,
                           "url":doc["url"]+"#"+h["id"]})
    js=json.dumps(search,ensure_ascii=True,separators=(",",":"))
    (dest/prefix(locale).lstrip("/")/project/"search-index.js").write_text("window.WIKI_SEARCH="+js+";\n",encoding="utf8",newline="\n")
    print(f"Generated {info['name']}: {len(docs)} documents, {len(search)} searchable sections, {len(record_links(docs,'D'))} decisions and {len(record_links(docs,'C'))} cases.")
    return docs

def generate(destination, review_manifest=None, projects=APPROVED_PROJECTS, publication=False):
    projects=check_projects(projects)
    dest=destination.resolve()
    if dest==ROOT or dest.is_relative_to(ROOT) or ROOT.is_relative_to(dest):
        raise ValueError("Preview destination must be outside the repository")
    if dest.exists() and any(dest.iterdir()): raise ValueError("Destination must be empty")
    if review_manifest and (review_manifest.resolve().is_relative_to(dest) or review_manifest.resolve().is_relative_to(ROOT)):
        raise ValueError("Private review manifest must stay outside preview and repository")
    template=Template((ASSETS/"page.html").read_text(encoding="utf8"))
    (dest/"wiki/assets").mkdir(parents=True)
    assets=[(ASSETS/"wiki.css","wiki.css"),(ASSETS/"wiki.js","wiki.js"),(ROOT/"assets/css/institutional-brand.css","institutional-brand.css"),(ROOT/"assets/studio_logo.jpeg","studio_logo.jpeg")]
    assets += [(ROOT/PROJECTS[p]["logo"],PROJECTS[p]["preview_logo"]) for p in projects]
    for src,name in assets:
        if src.is_symlink(): raise ValueError("Unsafe asset")
        shutil.copyfile(src,dest/"wiki/assets"/name)
    rendered=[generate_project(dest,p,template,l,locales(p,publication)) for p in projects for l in locales(p,publication)]
    links="".join('<p><a href="/wiki/'+p+'/">'+esc(PROJECTS[p]["name"])+' \u2014 product and engineering</a></p>' for p in projects)
    (dest/"wiki/index.html").write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Studios 216 Wiki</title><link rel="stylesheet" href="/wiki/assets/wiki.css"><main style="padding:24px"><h1>Studios 216 Project Wiki</h1>'+links+'</main></html>',encoding="utf8",newline="\n")
    (dest/"robots.txt").write_text("User-agent: *\nDisallow: /\n",encoding="utf8",newline="\n")
    if review_manifest:
        manifest={"documents":[{k:d[k] for k in ("key","title","url","headings","sha256","render_sha256")} for docs in rendered for d in docs.values()]}
        manifest["revision"]=sha(json.dumps(manifest,sort_keys=True,separators=(",",":")).encode())
        review_manifest.parent.mkdir(parents=True,exist_ok=True)
        review_manifest.write_text("window.REVIEW_MANIFEST="+json.dumps(manifest,ensure_ascii=True,separators=(",",":"))+";\n",encoding="utf8",newline="\n")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--destination",type=Path,required=True)
    p.add_argument("--review-manifest",type=Path)
    p.add_argument("--with-wattswise",action="store_true",help="Isolated noindex WattsWise review")
    args=p.parse_args()
    generate(args.destination,args.review_manifest,WATTSWISE_CANDIDATE if args.with_wattswise else APPROVED_PROJECTS)

if __name__=="__main__":main()
