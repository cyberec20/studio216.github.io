"""Integrate approved public Wiki; offline candidate or explicitly authorized Pages build."""
from pathlib import Path
import re, json, html, shutil, tempfile, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from build_articles import _append_sitemap_entry
from build_wiki_preview import generate, load_documents, record_links

HOST="https://studios216.com"
NS="{http://www.sitemaps.org/schemas/sitemap/0.9}"
def esc(x):return html.escape(str(x),quote=True)
def text_only(x):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",x))).strip()
def metadata(title,desc,url,kind,image,entity):
    return f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}"><meta property="og:type" content="{kind}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{image}"><meta property="og:site_name" content="Studios 216"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{image}"><script type="application/ld+json">'+json.dumps(entity,ensure_ascii=True,separators=(",",":"))+"</script>"
def description(doc):
    # Extract first substantive paragraph from canonical rendered Markdown, not a duplicate copy.
    for p in re.findall(r"<p>(.*?)</p>",doc["body"],re.S):
        value=text_only(p)
        if len(value)>75 and not value.startswith(("Design origin.","Related reading.")):
            if len(value)>160:value=value[:157].rsplit(" ",1)[0]+"..."
            return value
    return "DentiTrace project documentation: "+doc["title"]+". Explore product design, clinical workflows and engineering decisions."
def integrate(source,dest,*,publication=False):
    if publication:
        if dest != source / "_site": raise ValueError("Wiki publication destination must be _site")
    elif dest.is_relative_to(source): raise ValueError("Integrated candidate must be outside repository")
    if (dest/"wiki").exists():raise ValueError("Unexpected existing wiki")
    with tempfile.TemporaryDirectory(dir=None if publication else dest.parent,prefix="wiki-build-") as tmp:
        tmp=Path(tmp);generate(tmp);shutil.move(str(tmp/"wiki"),str(dest/"wiki"))
    docs=load_documents();urls=[];image=HOST+"/dentitrace/assets/logo.webp"
    for key,d in docs.items():
        p=dest/d["url"].lstrip("/")
        if p.is_dir():p=p/"index.html"
        t=p.read_text(encoding="utf8");url=HOST+d["url"]
        title=d["title"]+" | DentiTrace Wiki | Studios 216";desc=description(d)
        entity={"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"inLanguage":"en","isPartOf":{"@id":HOST+"/#website"},"about":{"@id":HOST+"/dentitrace/#software"}},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Wiki","item":HOST+"/wiki/"},{"@type":"ListItem","position":2,"name":"DentiTrace","item":HOST+"/wiki/dentitrace/"}]+([{"@type":"ListItem","position":3,"name":d["title"],"item":url}] if key!="index.md" else [])}]}
        t=re.sub(r'<meta name="robots" content="noindex,nofollow">','<meta name="robots" content="index,follow">',t,count=1)
        t=re.sub(r'<meta name="description"[^>]*><title>.*?</title>',lambda _:metadata(title,desc,url,"website",image,entity),t,count=1,flags=re.S)
        assert 'rel="canonical"' in t,key
        t=t.replace('href="https://studios216.com/"','href="/"').replace('href="https://studios216.com/products/"','href="/products/"').replace('href="https://studios216.com/about.html"','href="/about.html"')
        t=t.replace('href="/wiki/assets/dentitrace-logo.webp"','href="/dentitrace/assets/logo.webp"').replace('src="/wiki/assets/dentitrace-logo.webp"','src="/dentitrace/assets/logo.webp"')
        t=t.replace('<nav class="crumb" aria-label="Breadcrumb">','<nav class="crumb" aria-label="Breadcrumb"><a href="/wiki/">Wiki</a> / ')
        p.write_text(t,encoding="utf8",newline="\n");urls.append(url)
    # Shared assets are served from their existing institutional locations.
    for old,new in [("/wiki/assets/institutional-brand.css","/assets/css/institutional-brand.css"),("/wiki/assets/studio_logo.jpeg","/assets/studio_logo.jpeg")]:
        for p in (dest/"wiki").rglob("*.html"):
            t=p.read_text(encoding="utf8");p.write_text(t.replace(old,new),encoding="utf8",newline="\n")
        (dest/old.lstrip("/")).unlink()
    (dest/"wiki/assets/dentitrace-logo.webp").unlink()
    title="Product & Engineering Documentation | Studios 216";desc="Explore the DentiTrace product wiki, strategic architecture decisions, human-led AI engineering and documented case studies."
    url=HOST+"/wiki/"
    entity={"@context":"https://schema.org","@type":"CollectionPage","@id":url+"#collection","url":url,"name":title,"description":desc,"isPartOf":{"@id":HOST+"/#website"},"mainEntity":{"@type":"ItemList","numberOfItems":1,"itemListElement":[{"@type":"ListItem","position":1,"name":"DentiTrace","url":HOST+"/wiki/dentitrace/"}]}}
    features=[]
    for kind,label in [("D","Featured strategic decisions"),("C","Featured engineering cases")]:
        links="".join(f'<a href="{esc(docs[k]["url"]+"#"+h["id"])}">{esc(h["title"])}</a>' for _,k,h in record_links(docs,kind)[:3])
        features.append(f'<section class="panel"><h2>{label}</h2><div class="record-grid">{links}</div></section>')
    page='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+metadata(title,desc,url,"website",HOST+"/assets/studio_logo.jpeg",entity)+'<link rel="stylesheet" href="/assets/css/institutional-brand.css"><link rel="stylesheet" href="/wiki/assets/wiki.css"></head><body><header class="topbar"><div class="top-inner"><a class="studio-brand-lockup" href="/"><img src="/assets/studio_logo.jpeg" alt="Studios 216"><span class="studio-brand-wordmark">STUDIOS<span class="studio-brand-wordmark__number">216</span></span></a><nav class="topnav"><a href="/products/">Products</a><a href="/articles/">Articles</a><a href="/tools/">Tools</a><a href="/wiki/" aria-current="page">Wiki</a><a href="/about.html">About</a></nav></div></header><main style="padding:24px;max-width:1000px"><h1>Product &amp; Engineering Documentation</h1><p class="lead">'+esc(desc)+'</p><section class="hero"><img src="/dentitrace/assets/logo.webp" width="80" height="80" alt="DentiTrace logo"><h2>DentiTrace</h2><p>'+str(len(docs))+' documents · '+str(len(record_links(docs,"D")))+' decisions · '+str(len(record_links(docs,"C")))+' case studies</p><p><a href="/wiki/dentitrace/">Explore the project wiki</a> · <a href="https://dentitrace.studios216.com/">Product information</a></p><div class="perspectives"><a class="perspective" href="/wiki/dentitrace/docs/product-overview.html">The Product</a><a class="perspective" href="/wiki/dentitrace/decisions/">The Decisions</a><a class="perspective" href="/wiki/dentitrace/engineering/">The Engineering</a></div></section>'+''.join(features)+'</main><footer class="footer">&copy; 2025-2026 Studios 216. All rights reserved.</footer></body></html>'
    (dest/"wiki/index.html").write_text(page,encoding="utf8",newline="\n");urls.append(url)
    # Use the canonical article sitemap writer's entry contract, adding only actual indexable wiki URLs.
    tree=ET.parse(dest/"sitemap.xml");root=tree.getroot()
    existing={x.text for x in root.findall(NS+"url/"+NS+"loc")}
    for u in sorted(urls):
        if u in existing:raise ValueError("Duplicate sitemap URL")
        _append_sitemap_entry(root,NS,{"loc":u})
    ET.register_namespace("",NS[1:-1]);ET.indent(tree,space="  ")
    (dest/"sitemap.xml").write_bytes(ET.tostring(root,encoding="utf8",xml_declaration=True)+b"\n")
    return None
