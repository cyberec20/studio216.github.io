"""Integrate approved public Wiki; offline candidate or explicitly authorized Pages build."""
from pathlib import Path
import re, json, html, shutil, tempfile, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from build_articles import _append_sitemap_entry
from build_wiki_preview import generate, load_documents, record_links
from wiki_projects import PROJECTS, APPROVED_PROJECTS, check_projects
from wiki_locales import locales, hub_locales, prefix as wiki_prefix, translate, shell, switch, alternate

HOST="https://studios216.com"
NS="{http://www.sitemaps.org/schemas/sitemap/0.9}"
def esc(x):return html.escape(str(x),quote=True)
def text_only(x):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",x))).strip()
def metadata(title,desc,url,kind,image,entity):
    return f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}"><meta property="og:type" content="{kind}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{image}"><meta property="og:site_name" content="Studios 216"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{image}"><script type="application/ld+json">'+json.dumps(entity,ensure_ascii=True,separators=(",",":"))+"</script>"
WIKI_DESCRIPTIONS = {
    "index.md": "DentiTrace v1.0.3 project wiki: dental practice workflows, clinical continuity, architecture decisions and human-led AI engineering case studies.",
    "decisions/index.md": "Explore documented DentiTrace product and architecture decisions, design alternatives, trade-offs and the distinction between intent and released behavior.",
    "decisions/architecture-decisions.md": "DentiTrace architecture decisions on clinic context, authority, authorization and interaction boundaries, with documented rationale and trade-offs.",
    "decisions/clinical-design-decisions.md": "Clinical design decisions in DentiTrace: longitudinal care, encounter evidence, historical records and the meaning of clinical information.",
    "decisions/commercial-design-decisions.md": "Commercial design decisions in DentiTrace, including payment-provider change, verified purchases, cancellation, refunds and clinic access.",
    "decisions/product-vision-and-scope.md": "DentiTrace product scope and design rationale, including meaningful clinical and financial analytics, demo data and currency boundaries.",
    "decisions/evolution-and-tradeoffs.md": "How DentiTrace evolved from original requirements through scope changes, reconciled implementation evidence and decisions to preserve existing behavior.",
    "docs/architecture.md": "Conceptual DentiTrace architecture: browser interface, application service, clinical and practice data, and separate document and background processing.",
    "docs/clinic-and-account.md": "DentiTrace clinic and account management: authorized settings, membership, storage, commercial access and conditional referral rewards.",
    "docs/clinical-care.md": "DentiTrace clinical continuity: patient records, encounters, diagnoses, specialty forms, prescriptions and explicit retrieval of previous information.",
    "docs/collaboration.md": "How authorized DentiTrace teams coordinate distinct clinical forms, clinic membership, delegated scheduling and temporary encounter invitations.",
    "docs/dental-chart.md": "DentiTrace interactive odontogram: permanent, primary and mixed dentition, FDI and Universal notation, tooth findings and chart history.",
    "docs/documents-and-history.md": "Supported DentiTrace clinical PDFs, prescriptions, consent documents and historical encounters, with record, permission and access conditions.",
    "docs/product-overview.md": "DentiTrace dental practice management software: patient records, odontograms, specialty workflows, team coordination, scheduling and treatment finances.",
    "docs/quality-and-evolution.md": "DentiTrace release evolution and engineering verification, including unit, integration, browser and document checks and their evidence boundaries.",
    "docs/scheduling.md": "DentiTrace appointment scheduling: authorized booking, recurring availability, schedule exceptions, conflict review and calendar export.",
    "docs/trust-and-responsibilities.md": "DentiTrace clinic context, authorization, audit records, historical information and the professional responsibilities of dental teams.",
    "engineering/case-studies.md": "Dated DentiTrace engineering case studies: human decisions, AI-assisted implementation, release checks and limitations of the recorded evidence.",
    "engineering/index.md": "Human-led AI-assisted engineering in DentiTrace: documented decisions, structured thinking, implementation controls and prioritized case studies.",
    "engineering/human-led-ai-development.md": "How the DentiTrace owner directs scope, decisions and acceptance while AI assistants contribute investigation, implementation and verification.",
    "engineering/implementation-governance.md": "DentiTrace implementation governance: bounded changes, acceptance criteria, side-effect review and documented correction of scope deviations.",
    "engineering/knowledge-and-context-management.md": "DentiTrace knowledge management: retrieving requirements, decisions, source code and verification evidence through complementary context tools.",
    "engineering/production-readiness.md": "DentiTrace release discipline: distinguish source, build, accepted candidate and deployed product, with owner authorization and verification.",
    "engineering/specification-driven-engineering.md": "DentiTrace specification-driven engineering: requirements, design decisions, bounded plans, observable acceptance and implementation evidence.",
    "engineering/structured-thinking-and-decision-making.md": "Documented DentiTrace decision-making: structured analysis, alternatives, causal reasoning and control from investigation to implementation.",
    "engineering/verification-and-regression.md": "DentiTrace verification and regression: what source, unit, integration, browser, document and production observations can establish."
}

def description(doc):
    # Extract first substantive paragraph from canonical rendered Markdown, not a duplicate copy.
    for p in re.findall(r"<p>(.*?)</p>",doc["body"],re.S):
        value=text_only(p)
        if len(value)>75 and not value.startswith(("Design origin.","Related reading.","Origen del diseño.","Lectura relacionada.")):
            if len(value)>160:value=value[:157].rsplit(" ",1)[0]+"..."
            return value
    if doc.get("locale")=="es": return doc["title"]+" | Documentación de "+PROJECTS[doc["project"]]["name"]+". Flujos de trabajo, decisiones de producto e ingeniería."
    return "DentiTrace project documentation: "+doc["title"]+". Explore product design, clinical workflows and engineering decisions." if doc["project"]=="dentitrace" else "WattsWise project documentation: "+doc["title"]+". Electrical calculation tools, product decisions and engineering."
def instrument_wiki_actions(page, *, hub=False, project="dentitrace", locale="en"):
    """Only explicit product actions; ordinary reference and legal links stay untouched."""
    info=PROJECTS[project]
    def link(old, event, placement, target):
        nonlocal page
        assert page.count(old) == 1, (placement, page.count(old))
        attrs = (f' data-analytics-event="{event}" data-product-id="{project}"'
                 f' data-product-name="{info["name"]}" data-analytics-placement="{placement}"'
                 f' data-analytics-destination="{target}"')
        page = page.replace(old, old.replace(">", attrs + ">", 1), 1)
    app = info["product_url"]
    if hub:
        link(f'<a href="{app}">Product information</a>', "product_click", project+"_wiki_hub", app)
        if "install_url" in info: link(f'<a href="{info["install_url"]}">{info["install_label"]}</a>', "product_cta_click", project+"_wiki_hub_install", info["install_url"])
    else:
        header=info.get("install_url",app);label=info.get("install_label","Open "+info["name"])
        link(f'<a href="{header}">{esc(translate(label,locale))}</a>', "product_cta_click", project+"_wiki_header", header)
        link(f'<a href="{app}">{translate("Product information",locale)}</a>', "product_click", project+"_wiki_footer", app)
        if project=="dentitrace":
            link(f'<a href="{app}pricing">{translate("Pricing",locale)}</a>', "product_click", "dentitrace_wiki_pricing", app+"pricing")
    return page

def integrate(source,dest,*,publication=False,projects=APPROVED_PROJECTS):
    projects=check_projects(projects)
    if publication and projects!=APPROVED_PROJECTS: raise ValueError("Unapproved Wiki publication")
    if publication:
        if dest != source / "_site": raise ValueError("Wiki publication destination must be _site")
    elif dest.is_relative_to(source): raise ValueError("Integrated candidate must be outside repository")
    if (dest/"wiki").exists():raise ValueError("Unexpected existing wiki")
    with tempfile.TemporaryDirectory(dir=None if publication else dest.parent,prefix="wiki-build-") as tmp:
        tmp=Path(tmp);generate(tmp,projects=projects,publication=publication);shutil.move(str(tmp/"wiki"),str(dest/"wiki"))
    urls=[]
    for project in projects:
      for locale in locales(project,publication):
        docs=load_documents(project,locale)
        info=PROJECTS[project];image=HOST+"/"+info["logo"]
        for key,d in docs.items():
            p=dest/d["url"].lstrip("/")
            if p.is_dir():p=p/"index.html"
            t=p.read_text(encoding="utf8");url=HOST+d["url"]
            title=d["title"]+" | "+info["name"]+(" Wiki | Studios 216" if locale=="en" else " | Wiki | Studios 216");desc=(WIKI_DESCRIPTIONS.get(key) if project=="dentitrace" and locale=="en" else None) or description(d)
            entity={"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"inLanguage":locale,"isPartOf":{"@id":HOST+"/#website"},"about":{"@id":HOST+"/"+project+"/#software"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Wiki","item":HOST+wiki_prefix(locale)},{"@type":"ListItem","position":2,"name":info["name"],"item":HOST+wiki_prefix(locale)+project+"/"}]+([{"@type":"ListItem","position":3,"name":d["title"],"item":url}] if key!="index.md" else [])}]}
            t=re.sub(r'<meta name="robots" content="noindex,nofollow">','<meta name="robots" content="index,follow">',t,count=1)
            t=re.sub(r'<meta name="description"[^>]*><title>.*?</title>',lambda _:metadata(title,desc,url,"website",image,entity)+alternate(d["url"],locale,locales(project,publication)),t,count=1,flags=re.S)
            assert 'rel="canonical"' in t,key
            t=t.replace('href="https://studios216.com/"','href="/"').replace('href="https://studios216.com/products/"','href="/products/"').replace('href="https://studios216.com/about.html"','href="/about.html"')
            t=t.replace('/wiki/assets/'+info['preview_logo'],'/'+info['logo'])
            crumb='<nav class="crumb" aria-label="'+translate("Breadcrumb",locale)+'">'
            t=t.replace(crumb,crumb+'<a href="'+wiki_prefix(locale)+'">Wiki</a> / ')
            t=instrument_wiki_actions(t,project=project,locale=locale)
            p.write_text(t,encoding="utf8",newline="\n");urls.append(url)
    # Shared assets are served from their existing institutional locations.
    for old,new in [("/wiki/assets/institutional-brand.css","/assets/css/institutional-brand.css"),("/wiki/assets/studio_logo.jpeg","/assets/studio_logo.jpeg")]:
        for p in (dest/"wiki").rglob("*.html"):
            t=p.read_text(encoding="utf8");p.write_text(t.replace(old,new),encoding="utf8",newline="\n")
        (dest/old.lstrip("/")).unlink()
    for project in projects: (dest/"wiki/assets"/PROJECTS[project]["preview_logo"]).unlink()
    for locale in hub_locales(projects,publication):
        all_docs={p:load_documents(p,locale) for p in projects}
        title="Product & Engineering Documentation | Studios 216";desc="Explore the DentiTrace product wiki, strategic architecture decisions, human-led AI engineering and documented case studies."
        if "wattswise" in projects: desc="Explore DentiTrace and WattsWise: dental and electrical software documentation, architecture decisions and human-led AI engineering case studies."
        if locale=="es":
            title="Documentación de producto e ingeniería | Studios 216"
            desc="Explora DentiTrace y WattsWise: documentación de software dental y eléctrico, decisiones de arquitectura y casos de ingeniería de IA bajo dirección humana." if "wattswise" in projects else "Explora DentiTrace: documentación de software dental, decisiones de arquitectura y casos de ingeniería de IA bajo dirección humana."
        url=HOST+wiki_prefix(locale)
        entity={"@context":"https://schema.org","@type":"CollectionPage","@id":url+"#collection","url":url,"name":title,"description":desc,"inLanguage":locale,"isPartOf":{"@id":HOST+"/#website"},"mainEntity":{"@type":"ItemList","numberOfItems":1,"itemListElement":[{"@type":"ListItem","position":1,"name":"DentiTrace","url":HOST+wiki_prefix(locale)+"dentitrace/"}]}}
        if "wattswise" in projects:
            entity["mainEntity"]["numberOfItems"]=len(projects)
            entity["mainEntity"]["itemListElement"]=[{"@type":"ListItem","position":i,"name":PROJECTS[p]["name"],"url":HOST+wiki_prefix(locale)+p+"/"} for i,p in enumerate(projects,1)]
        # The hub is a knowledge directory, not a product sales landing.
        # Scope layout to this generated page so individual project documentation stays unchanged.
        hub_styles = """<style>
    .wiki-hub{max-width:1240px;width:100%;margin:auto;padding:clamp(16px,3vw,38px)}
    .hub-intro{max-width:820px;margin:0 0 26px}.hub-intro h1{margin:.3rem 0 .6rem}
    .hub-intro .lead{margin:0;max-width:75ch}.hub-intro .kicker{margin:0}
    .hub-section-title{font-size:1.45rem;margin:0 0 12px}
    .hub-project-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
    .hub-project-grid.single{grid-template-columns:minmax(0,1fr)}
    .hub-project{min-width:0;display:flex;flex-direction:column;padding:22px;border:1px solid var(--line);border-radius:14px;background:linear-gradient(145deg,#f1f8fc,#fff 75%)}
    .hub-project-head{display:flex;align-items:center;gap:14px}.hub-project-head img{width:52px;height:52px;object-fit:contain;border-radius:8px;flex:none}
    .hub-project-head h3{font-size:1.55rem;margin:0}.hub-project .hub-summary{margin:.8rem 0 1rem;color:var(--ink);line-height:1.55}
    .hub-project .stats{padding:12px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);gap:8px}
    .hub-project .stats strong{font-size:1.55rem;line-height:1.3}.hub-project .stats span{display:block;line-height:1.35}
    .hub-primary{display:inline-flex;align-items:center;justify-content:center;align-self:flex-start;margin:16px 0 13px;padding:10px 16px;border:1px solid #075477;background:#075477;color:#fff;border-radius:8px;text-decoration:none;font-weight:750;line-height:1.35}
    .hub-primary:hover{background:var(--deep);color:#fff}.hub-routes{display:grid;gap:6px;margin:0 0 14px}
    .hub-routes a{display:flex;align-items:baseline;justify-content:space-between;gap:10px;border-bottom:1px solid var(--line);padding:7px 0;text-decoration:none;line-height:1.4}
    .hub-routes a strong{color:var(--blue);font-size:.93rem}.hub-routes a small{font-size:.79rem;color:var(--muted);text-align:right}
    .hub-secondary{margin:auto 0 0;display:flex;flex-wrap:wrap;gap:4px 16px;font-size:.86rem;line-height:1.5}
    .hub-featured{margin-top:38px;padding-top:25px;border-top:1px solid var(--line)}
    .hub-featured>.lead{margin:.35rem 0 20px;font-size:1rem}
    .hub-feature-project{margin:0 0 24px;border:1px solid var(--line);border-radius:12px;padding:20px;background:#f8fbfc}
    .hub-feature-project>h3{margin:0 0 14px;font-size:1.35rem}
    .hub-feature-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
    .hub-feature-group{min-width:0;display:flex;flex-direction:column}.hub-feature-group h4{margin:0 0 8px;font-size:.93rem;color:var(--muted);font-weight:750}
    .hub-feature-group ol{list-style:none;margin:0 0 12px;padding:0;display:grid;gap:7px}
    .hub-feature-group li{margin:0}.hub-feature-group li a{display:block;padding:10px 12px;background:#fff;border:1px solid var(--line);border-radius:7px;text-decoration:none;font-weight:650;line-height:1.4;overflow-wrap:anywhere}
    .hub-feature-group li a:hover{background:var(--mist);border-color:var(--blue)}.hub-all{margin-top:auto;font-size:.86rem;font-weight:700;align-self:flex-start}
    @media(max-width:760px){.hub-project-grid,.hub-feature-grid{grid-template-columns:minmax(0,1fr)}.hub-project,.hub-feature-project{padding:16px}.hub-project-head img{width:44px;height:44px}.hub-featured{margin-top:27px}.hub-routes a small{max-width:52%}.hub-primary{align-self:stretch}}
    @media(max-width:360px){.hub-routes a{display:block}.hub-routes a small{display:block;text-align:left;max-width:none}.hub-project .stats strong{font-size:1.3rem}}
    .hub-quick{display:none}.hub-project .hub-primary{margin:2px 0 14px}.hub-routes{margin-top:8px}
    @media(max-width:760px){.hub-quick{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.hub-quick a{flex:1 1 120px;border:1px solid #075477;border-radius:7px;color:#075477;background:#fff;padding:7px 9px;text-align:center;text-decoration:none;font-weight:750;font-size:.85rem;line-height:1.3}.hub-intro{margin-bottom:17px}.hub-intro .lead{font-size:1rem}.hub-intro h1{font-size:clamp(1.8rem,7vw,2.4rem)}.hub-project .hub-summary{margin:.5rem 0 .6rem}.hub-section-title{margin-bottom:9px}}
    </style>"""
        summaries = {
            "dentitrace": "Dental practice management: clinical continuity, patient records and coordinated work within the clinic.",
            "wattswise": "Electrical engineering calculations: shared context, bidirectional power relationships and connected calculation tools.",
        }
        cards=[]; featured=[]
        for project,project_docs in all_docs.items():
            info=PROJECTS[project];name=esc(info["name"]);prefix=wiki_prefix(locale)+project+"/"
            metrics=[(len(project_docs),"documents"),(len(record_links(project_docs,"D")),"decisions"),(len(record_links(project_docs,"C")),"case studies")]
            stats="".join(f'<div><strong>{n}</strong><span>{label}</span></div>' for n,label in metrics)
            routes=[("docs/product-overview.html","The Product",info["perspective"]),("decisions/","The Decisions","Rationale and trade-offs"),("engineering/","The Engineering","Development and case studies")]
            route_html="".join(f'<a href="{prefix+path}"><strong>{label}</strong><small>{esc(detail)}</small></a>' for path,label,detail in routes)
            external=f'<a href="{info["product_url"]}">Product information</a>'
            if "install_url" in info:
                external+=f'<a href="{info["install_url"]}">{info["install_label"]}</a>'
            card=(f'<article class="hub-project" aria-labelledby="{project}-title"><div class="hub-project-head"><img src="/{esc(info["logo"])}" width="52" height="52" alt=""><h3 id="{project}-title">{name}</h3></div>'
                  f'<p class="hub-summary">{esc(summaries[project])}</p><a class="hub-primary" href="{prefix}">Explore {name} wiki</a><div class="stats">{stats}</div>'
                  f'<div class="hub-routes">{route_html}</div><p class="hub-secondary">{external}</p></article>')
            cards.append(instrument_wiki_actions(card,hub=True,project=project))
            groups=[]
            for kind,label,path,all_label in [("D","Strategic decisions","decisions/","Browse all decisions"),("C","Engineering case studies","engineering/","Browse all engineering cases")]:
                links="".join(f'<li><a href="{esc(project_docs[k]["url"]+"#"+h["id"])}">{esc(h["title"])}</a></li>' for _,k,h in record_links(project_docs,kind)[:3])
                groups.append(f'<div class="hub-feature-group"><h4>{label}</h4><ol>{links}</ol><a class="hub-all" href="{prefix+path}">{all_label} for {name}</a></div>')
            featured.append(f'<section class="hub-feature-project" aria-labelledby="{project}-featured"><h3 id="{project}-featured">{name}</h3><div class="hub-feature-grid">{"".join(groups)}</div></section>')
        quick_links = "".join(f'<a href="{wiki_prefix(locale)}{project}/">{esc(PROJECTS[project]["name"])} wiki</a>' for project in all_docs)
        quick_nav = '<nav class="hub-quick" aria-label="Quick project access">'+quick_links+'</nav>' if len(cards)>1 else ""
        page='<!doctype html><html lang="'+locale+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+metadata(title,desc,url,"website",HOST+"/assets/studio_logo.jpeg",entity)+alternate(wiki_prefix(locale),locale,hub_locales(projects,publication))+'<link rel="stylesheet" href="/assets/css/institutional-brand.css"><link rel="stylesheet" href="/wiki/assets/wiki.css">'+hub_styles+'</head><body><header class="topbar"><div class="top-inner"><a class="studio-brand-lockup" href="/"><img src="/assets/studio_logo.jpeg" alt="Studios 216"><span class="studio-brand-wordmark">STUDIOS<span class="studio-brand-wordmark__number">216</span></span></a><nav class="topnav"><a href="/products/">Products</a><a href="/articles/">Articles</a><a href="/tools/">Tools</a><a href="/wiki/" aria-current="page">Wiki</a><a href="/about.html">About</a></nav></div></header><main id="main" class="wiki-hub"><div class="hub-intro"><p class="kicker">Studios 216 Wiki</p><h1>Product &amp; Engineering Documentation</h1><p class="lead">'+esc(desc)+'</p>'+quick_nav+'</div><section aria-labelledby="hub-projects"><h2 id="hub-projects" class="hub-section-title">Explore by project</h2><div class="hub-project-grid'+(' single' if len(cards)==1 else '')+'">'+"".join(cards)+'</div></section><section class="hub-featured" aria-labelledby="hub-featured"><h2 id="hub-featured" class="hub-section-title">Featured decisions and engineering cases</h2><p class="lead">Start with the rationale behind key design choices, then explore how engineering challenges were addressed.</p>'+"".join(featured)+'</section></main><footer class="footer">&copy; 2025-2026 Studios 216. All rights reserved.</footer></body></html>'
        head,body=page.split("<body>",1)
        body=shell(body,locale).replace("All rights reserved.","Todos los derechos reservados.") if locale=="es" else body
        page=head+"<body>"+body
        page=page.replace("</nav></div></header>","</nav>"+switch(wiki_prefix(locale),locale,hub_locales(projects,publication))+"</div></header>",1)
        (dest/(wiki_prefix(locale).lstrip("/")+"index.html")).write_text(page,encoding="utf8",newline="\n");urls.append(url)
    # Use the canonical article sitemap writer's entry contract, adding only actual indexable wiki URLs.
    tree=ET.parse(dest/"sitemap.xml");root=tree.getroot()
    existing={x.text for x in root.findall(NS+"url/"+NS+"loc")}
    for u in sorted(urls):
        if u in existing:raise ValueError("Duplicate sitemap URL")
        _append_sitemap_entry(root,NS,{"loc":u})
    ET.register_namespace("",NS[1:-1]);ET.indent(tree,space="  ")
    (dest/"sitemap.xml").write_bytes(ET.tostring(root,encoding="utf8",xml_declaration=True)+b"\n")
    return None
