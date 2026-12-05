"""Build public agent context from the same publication inventory as HTML."""
from pathlib import Path
from html.parser import HTMLParser
from html import escape
from urllib.parse import urlsplit, urljoin
from urllib.robotparser import RobotFileParser
import re
import json
import xml.etree.ElementTree as ET

HOST = "https://studios216.com"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
ALLOW = ("Googlebot","Bingbot","OAI-SearchBot","ChatGPT-User","Claude-SearchBot","Claude-User","PerplexityBot","Perplexity-User","Applebot")
DENY = ("GPTBot","ClaudeBot","Applebot-Extended","Google-Extended","CCBot")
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

def inventory(source, dest, wiki):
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
    for _,meta in load_metadata():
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
    if wiki:
        from build_wiki_preview import load_documents
        for key,d in load_documents().items():
            rel=route(HOST+d["url"])
            if rel not in pages: raise ValueError("Wiki page not in sitemap: "+rel)
            md[rel]=("wiki/dentitrace/"+key,read_source(source,"content/wiki/dentitrace/"+key))
    elif any(x.startswith("wiki/") for x in pages):
        raise ValueError("Wiki publication boundary violated")
    def group(rel):
        if rel.startswith("wiki/dentitrace/"):
            part=rel.split("/")[2]
            return "wiki/dentitrace/"+part+"/" if part in ("docs","decisions","engineering") else "wiki/dentitrace/"
        if rel.startswith("wiki/"): return "wiki/"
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
    parents={"products/":"","dentitrace/":"products/","diffdocs/":"products/","wattswise/":"products/","articles/":"","articles/en/":"articles/","articles/es/":"articles/","tools/":"","wiki/":"","wiki/dentitrace/":"wiki/","wiki/dentitrace/docs/":"wiki/dentitrace/","wiki/dentitrace/decisions/":"wiki/dentitrace/","wiki/dentitrace/engineering/":"wiki/dentitrace/"}
    generated={path:body for path,body in md.values()}
    def consolidated(path, body):
        # Links in the concatenated corpus must retain their original document context.
        return re.sub(r"(\]\()([^)\s]+)(\))",lambda m:m[1]+urljoin(HOST+"/"+path,m[2])+m[3],body)
    if wiki:
        generated["wiki/dentitrace/llms-full.txt"]="# DentiTrace public project wiki\n\n"+"\n\n---\n\n".join("Canonical source: "+pages[rel][0]+"\n\n"+consolidated(path,body) for rel,(path,body) in md.items() if path.startswith("wiki/"))
    for g,rels in groups.items():
        lines=["# "+names[g],"","> Public, publisher-curated context for search and user-directed retrieval. Cite canonical HTML for current information.",""]
        if g=="": lines.extend(["Studios 216 publishes software, educational products, articles and public tools. Content may be in English or Spanish. This index does not grant training permission; see robots.txt.",""])
        if g in parents: lines.extend(["## Parent index","",entry("Parent index",parents[g]+"llms.txt"),""])
        children=[c for c,p in parents.items() if p==g and c in groups]
        if children:
            lines+=["## Sections",""]+[entry(names[c],c+"llms.txt") for c in children]+[""]
        if g=="":
            lines+=["## Software products",""]+[entry(names[c],c+"llms.txt") for c in ("dentitrace/","diffdocs/","wattswise/") if c in groups]+[""]
        if wiki and g in ("dentitrace/","wiki/dentitrace/"):
            other="wiki/dentitrace/" if g=="dentitrace/" else "dentitrace/"
            lines+=["## Related documentation","",entry(names[other],other+"llms.txt"),""]
        lines+=["## Public pages",""]
        for rel in rels:
            url,h=pages[rel]
            lines.append(entry(h.title or rel,url.removeprefix(HOST+"/"),h.description))
            if rel in md: lines.append(entry((h.title or rel)+" (Markdown)",md[rel][0]))
        if g=="wiki/dentitrace/":
            lines+=["","## Consolidated documentation","",entry("Complete public DentiTrace wiki","wiki/dentitrace/llms-full.txt")]
        if g=="":
            lines+=["","## Discovery controls","",entry("Sitemap","sitemap.xml"),entry("Crawler preferences","robots.txt")]
        generated[g+"llms.txt"]="\n".join(lines).rstrip()+"\n"
    associations={rel:(group(rel)+"llms.txt",md.get(rel,("",))[0]) for rel in pages}
    return generated,associations

def markup(index,md):
    result=f'<link rel="describedby" href="/{escape(index,quote=True)}">'
    if md: result+=f'\n  <link rel="alternate" type="text/markdown" href="/{escape(md,quote=True)}">'
    return result

def generate(source,dest,wiki):
    generated,assoc=inventory(source,dest,wiki)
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

def validate(source,dest,wiki):
    errors=[]
    try:
        expected,assoc=inventory(source,dest,wiki)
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
        rp=RobotFileParser()
        rp.parse((dest/"robots.txt").read_text(encoding="utf8").splitlines())
        # Specific opt-outs precede the general Applebot group for prefix-based parsers.
        for bot in ALLOW:
            for url in (HOST+"/",HOST+"/llms.txt",HOST+"/articles/llms.txt"):
                if not rp.can_fetch(bot,url): errors.append("Search crawler blocked: "+bot)
        for bot in DENY:
            if rp.can_fetch(bot,HOST+"/llms.txt"): errors.append("Training opt-out missing: "+bot)
        if not wiki and (dest/"wiki").exists(): errors.append("Unexpected wiki in ordinary artifact")
        return approved,errors
    except Exception as exc:
        return set(),["Agent context validation failed: "+str(exc)]
