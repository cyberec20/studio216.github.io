"""Build public agent context from the same publication inventory as HTML."""
from pathlib import Path
from html.parser import HTMLParser
from html import escape
from urllib.parse import urlsplit, urljoin
import re
import json
import xml.etree.ElementTree as ET
from wiki_projects import PROJECTS, APPROVED_PROJECTS, check_projects
from wiki_locales import locales, hub_locales, prefix as wiki_prefix

HOST = "https://studios216.com"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
PRODUCTS = ("dentitrace","diffdocs","wattswise")

class Head(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.robots = []
        self.canonical = []
        self.links = []
        self.in_title = False
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="title": self.in_title=True
        if tag=="meta":
            if a.get("name","").lower()=="description": self.description=a.get("content","")
            if a.get("name","").lower()=="robots": self.robots.append(a.get("content",""))
        if tag=="link":
            self.links.append(a)
            if a.get("rel")=="canonical": self.canonical.append(a.get("href"))
    def handle_endtag(self,tag):
        if tag=="title": self.in_title=False
    def handle_data(self,data):
        if self.in_title: self.title+=data

def route(url):
    p=urlsplit(url)
    if p.scheme!="https" or p.netloc!="studios216.com" or p.query or p.fragment or ".." in p.path.split("/"):
        raise ValueError("Unexpected public URL: "+url)
    path=p.path.lstrip("/")
    return path+"index.html" if p.path.endswith("/") else path

def clean(value):
    return " ".join(value.split()).replace("[","(").replace("]",")")

def entry(label, path, desc=""):
    return "- ["+clean(label)+"]("+HOST+"/"+path.lstrip("/")+")"+(": "+clean(desc) if desc else "")

def read_source(root, rel):
    p=root/rel
    if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
        raise ValueError("Invalid approved Markdown source: "+str(rel))
    return p.read_text(encoding="utf-8-sig").rstrip()+"\n"

def inventory(source, dest, wiki, *, projects=APPROVED_PROJECTS, review_pending=False):
    projects=check_projects(projects)
    urls=[n.text for n in ET.parse(dest/"sitemap.xml").getroot().findall(NS+"url/"+NS+"loc")]
    if len(urls)!=len(set(urls)): raise ValueError("Duplicate sitemap routes")
    pages={}
    for url in urls:
        rel=route(url)
        h=Head((dest/rel).read_text(encoding="utf8"))
        if h.canonical != [url] or any("noindex" in x.lower() for x in h.robots):
            raise ValueError("Noncanonical or noindex route in sitemap: "+url)
        pages[rel]=(url,h)
    md={}
    article_source={}
    # Only published article entries from the canonical public editorial inventory.
    posts=json.loads((dest/"articles/posts.json").read_text(encoding="utf8"))
    from build_articles import load_metadata
    for _,meta in load_metadata(review_pending=review_pending):
        if meta["status"]!="published": continue
        for lang,v in meta["versions"].items():
            article_source[f"articles/{lang}/{v['slug']}/index.html"]=v["source"]
    for post in posts:
        rel=route(HOST+post["url"])
        if rel not in pages or rel not in article_source:
            raise ValueError("Article is not in approved publication inventory: "+rel)
        src=article_source[rel]
        if not src.startswith("content/articles/") or not src.endswith(".md"):
            raise ValueError("Invalid article source path")
        md[rel]=(rel.removesuffix(".html")+".md",read_source(source,src))
    active_locales=tuple(l for l in hub_locales(projects) if wiki_prefix(l).lstrip("/")+"index.html" in pages) if wiki else ()
    prefixes={}
    if wiki:
        from build_wiki_preview import load_documents
        if "en" not in active_locales: raise ValueError("Missing English Wiki hub")
        for project in projects:
            for locale in locales(project):
                prefix=wiki_prefix(locale).lstrip("/")+project+"/"
                if prefix+"index.html" not in pages:
                    if locale in active_locales: raise ValueError("Missing project locale: "+prefix)
                    continue
                prefixes[prefix]=(project,locale)
                for key,d in load_documents(project,locale).items():
                    rel=route(HOST+d["url"])
                    if rel not in pages: raise ValueError("Wiki page not in sitemap: "+rel)
                    src="content/wiki/"+(project if locale=="en" else "locales/"+locale+"/"+project)+"/"+key
                    md[rel]=(prefix+key,read_source(source,src))
        hubs={wiki_prefix(l).lstrip("/")+"index.html" for l in active_locales}
        if any(rel.startswith("wiki/") and rel not in hubs and rel not in md for rel in pages): raise ValueError("Unexpected Wiki route")
    elif any(x.startswith("wiki/") for x in pages):
        raise ValueError("Wiki publication boundary violated")
    def group(rel):
        for prefix in prefixes:
            if rel.startswith(prefix):
                part=rel.removeprefix(prefix).split("/")[0]
                return prefix+part+"/" if part in ("docs","decisions","engineering") else prefix
        if rel.startswith("wiki/"): return rel.removesuffix("index.html")
        if rel=="es/index.html":return "es/"
        if rel=="es/productos/index.html":return "es/productos/"
        if rel.startswith("articles/"):
            part=rel.split("/")[1]
            return "articles/"+part+"/" if part in ("en","es") else "articles/"
        if rel.split("/")[0] in PRODUCTS: return rel.split("/")[0]+"/"
        if rel.startswith(("tools/","es/herramientas/")): return "tools/"
        if rel=="products/index.html" or (rel.split("/")[0] in product_slugs): return "products/"
        return ""
    product_slugs={p["slug"] for p in json.loads((source/"data/products.json").read_text(encoding="utf8"))["products"] if p.get("show_in_catalog")}
    groups={}
    for rel in pages: groups.setdefault(group(rel),[]).append(rel)
    names={"":"Studios 216","products/":"Product catalog","dentitrace/":"DentiTrace","diffdocs/":"DiffDocs","wattswise/":"WattsWise","articles/":"Articles","articles/en/":"Articles in English","articles/es/":"Articulos en espanol","tools/":"Public tools","wiki/":"Product and engineering wiki","wiki/dentitrace/":"DentiTrace project wiki","wiki/dentitrace/docs/":"DentiTrace product documentation","wiki/dentitrace/decisions/":"DentiTrace decisions","wiki/dentitrace/engineering/":"DentiTrace engineering"}
    names.update({"es/":"Studios 216 en español","es/productos/":"Catálogo de productos"})
    parents={"es/":"","es/productos/":"es/","products/":"","dentitrace/":"products/","diffdocs/":"products/","wattswise/":"products/","articles/":"","articles/en/":"articles/","articles/es/":"articles/","tools/":"","wiki/":"","wiki/dentitrace/":"wiki/","wiki/dentitrace/docs/":"wiki/dentitrace/","wiki/dentitrace/decisions/":"wiki/dentitrace/","wiki/dentitrace/engineering/":"wiki/dentitrace/"}
    if wiki and "wattswise" in projects:
        names["wiki/wattswise/"]="WattsWise project wiki";parents["wiki/wattswise/"]="wiki/"
        for group_name,label in [("docs","product documentation"),("decisions","decisions"),("engineering","engineering")]:
            k="wiki/wattswise/"+group_name+"/";names[k]="WattsWise "+label;parents[k]="wiki/wattswise/"
    for locale in active_locales:
        if locale=="en":continue
        hub=wiki_prefix(locale).lstrip("/")
        names[hub]="Wiki de producto e ingeniería";parents[hub]="wiki/"
    for prefix,(project,locale) in prefixes.items():
        if locale=="en":continue
        names[prefix]="Wiki de "+PROJECTS[project]["name"];parents[prefix]=wiki_prefix(locale).lstrip("/")
        for part,label in (("docs","Documentación de producto"),("decisions","Decisiones"),("engineering","Ingeniería")):
            names[prefix+part+"/"]=label+" de "+PROJECTS[project]["name"];parents[prefix+part+"/"]=prefix
    generated={path:body for path,body in md.values()}
    def consolidated(path, body):
        # Links in the concatenated corpus must retain their original document context.
        return re.sub(r"(\]\()([^)\s]+)(\))",lambda m:m[1]+urljoin(HOST+"/"+path,m[2])+m[3],body)
    if wiki:
        for prefix,(project,locale) in prefixes.items():
            generated[prefix+"llms-full.txt"]="# "+names[prefix]+"\n\n"+"\n\n---\n\n".join(("Fuente canónica: " if locale=="es" else "Canonical source: ")+pages[rel][0]+"\n\n"+consolidated(path,body) for rel,(path,body) in md.items() if path.startswith(prefix))
    for g,rels in groups.items():
        lines=["# "+names[g],"","> Public, publisher-curated context for search and user-directed retrieval. Cite canonical HTML for current information.",""]
        if g=="": lines.extend(["Studios 216 publishes software, educational products, articles and public tools. Content may be in English or Spanish. Crawler and AI-use preferences, including the Google-Extended exception, are specified in robots.txt; this index grants no additional rights.",""])
        if g in parents: lines.extend(["## Parent index","",entry("Parent index",parents[g]+"llms.txt"),""])
        children=[c for c,p in parents.items() if p==g and c in groups]
        if children:
            lines+=["## Sections",""]+[entry(names[c],c+"llms.txt") for c in children]+[""]
        if g=="":
            lines+=["## Software products",""]+[entry(names[c],c+"llms.txt") for c in ("dentitrace/","diffdocs/","wattswise/") if c in groups]+[""]
        if wiki:
            for project in projects:
                product=project+"/";prefix="wiki/"+product
                if g in (product,prefix):
                    other=prefix if g==product else product
                    lines+=["## Related documentation","",entry(names[other],other+"llms.txt"),""]
        lines+=["## Public pages",""]
        for rel in rels:
            url,h=pages[rel]
            lines.append(entry(h.title or rel,url.removeprefix(HOST+"/"),h.description))
            if rel in md: lines.append(entry((h.title or rel)+" (Markdown)",md[rel][0]))
        if wiki:
            for prefix,(project,locale) in prefixes.items():
                if g==prefix: lines+=["","## Consolidated documentation","",entry(("Wiki completo de " if locale=="es" else "Complete public ")+PROJECTS[project]["name"],prefix+"llms-full.txt")]
        if g=="":
            lines+=["","## Discovery controls","",entry("Sitemap","sitemap.xml"),entry("Crawler preferences","robots.txt")]
        if g.startswith("wiki/es/"):
            labels={"Public, publisher-curated context for search and user-directed retrieval. Cite canonical HTML for current information.":"Contexto público seleccionado por el editor para búsqueda y recuperación solicitada por el usuario. Cita el HTML canónico para información vigente.","## Parent index":"## Índice superior","Parent index":"Índice superior","## Sections":"## Secciones","## Public pages":"## Páginas públicas","## Consolidated documentation":"## Documentación consolidada"}
            lines=[next((line.replace(a,b,1) for a,b in labels.items() if a in line),line) for line in lines]
        generated[g+"llms.txt"]="\n".join(lines).rstrip()+"\n"
    associations={rel:(group(rel)+"llms.txt",md.get(rel,("",))[0]) for rel in pages}
    return generated,associations

def markup(index,md):
    result=f'<link rel="describedby" href="/{escape(index,quote=True)}">'
    if md: result+=f'\n  <link rel="alternate" type="text/markdown" href="/{escape(md,quote=True)}">'
    return result

def generate(source,dest,wiki,*,projects=APPROVED_PROJECTS, review_pending=False):
    generated,assoc=inventory(source,dest,wiki,projects=projects,review_pending=review_pending)
    for rel,body in generated.items():
        p=dest/rel
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body,encoding="utf8",newline="\n")
    for rel,(index,md) in assoc.items():
        p=dest/rel
        text=p.read_text(encoding="utf8")
        if markup(index,md) in text: continue
        text,n=re.subn(r"</head\s*>",lambda m:"  "+markup(index,md)+"\n"+m[0],text,count=1,flags=re.I)
        if n!=1: raise ValueError("Missing HTML head: "+rel)
        p.write_text(text,encoding="utf8",newline="\n")
    return {"indexes":sum(p.endswith("llms.txt") for p in generated),"markdown":sum(p.endswith(".md") for p in generated),"corpora":sum(p.endswith("llms-full.txt") for p in generated),"html_associations":len(assoc)}

def validate(source,dest,wiki,*,projects=APPROVED_PROJECTS, review_pending=False):
    errors=[]
    try:
        expected,assoc=inventory(source,dest,wiki,projects=projects,review_pending=review_pending)
        approved={p for p in expected if p.endswith(".md")}
        actual={p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file() and (p.name in ("llms.txt","llms-full.txt") or p.suffix==".md")}
        if actual!=set(expected): errors.append("Agent asset inventory mismatch: "+str(sorted(actual^set(expected))))
        for rel,body in expected.items():
            p=dest/rel
            if not p.is_file() or p.read_text(encoding="utf8")!=body: errors.append("Agent content fidelity mismatch: "+rel)
            if rel.endswith("llms.txt"):
                for url in re.findall(r"\]\((https://studios216\.com/[^)]+)\)",body):
                    if not (dest/route(url)).is_file(): errors.append("Broken agent link: "+url)
        for rel,(index,md) in assoc.items():
            h=Head((dest/rel).read_text(encoding="utf8"))
            if [a.get("href") for a in h.links if a.get("rel")=="describedby"]!=["/"+index]: errors.append("Incorrect describedby: "+rel)
            if [a.get("href") for a in h.links if a.get("rel")=="alternate" and a.get("type")=="text/markdown"]!=(["/"+md] if md else []): errors.append("Incorrect Markdown alternate: "+rel)
        from crawler_policy import validate as validate_crawler_policy
        errors.extend(validate_crawler_policy(source, dest))
        if not wiki and (dest/"wiki").exists(): errors.append("Unexpected wiki in ordinary artifact")
        return approved,errors
    except Exception as exc:
        return set(),["Agent context validation failed: "+str(exc)]
