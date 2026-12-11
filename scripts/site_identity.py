"""Canonical browser identity and public institutional navigation, applied at build time."""
from pathlib import Path
import html
import json
import re
from PIL import Image, ImageOps

ICON="/assets/identity"
CONTACT="mailto:contact@studios216.com"
ORDER=("products","wiki","articles","about")
ANCHOR=re.compile(r"<a\b[^>]*>.*?</a>",re.S|re.I)
HEAD=re.compile(r"<head\b[^>]*>.*?</head>",re.S|re.I)
HEADER=re.compile(r"<header\b[^>]*>.*?</header>",re.S|re.I)
NAV=re.compile(r"(<nav\b[^>]*>)(.*?)(</nav>)",re.S|re.I)
MOBILE=re.compile(r'(<div class="md:hidden flex items-center gap-4 text-sm">)(.*?)(</div>)',re.S)

def generate_icons(source:Path,dest:Path):
    with Image.open(source/"assets/studio_logo.jpeg") as opened:
        im=ImageOps.exif_transpose(opened).convert("RGB")
        master=ImageOps.pad(im,(512,512),method=Image.Resampling.LANCZOS,color="white")
        base=dest/ICON.lstrip("/")
        base.mkdir(parents=True,exist_ok=True)
        for size,name in [(32,"favicon-32.png"),(48,"favicon-48.png"),(180,"apple-touch-icon.png"),(192,"icon-192.png"),(512,"icon-512.png")]:
            master.resize((size,size),Image.Resampling.LANCZOS).save(base/name,optimize=True)
        master.save(dest/"favicon.ico",sizes=[(16,16),(32,32),(48,48)])
    (dest/"site.webmanifest").write_text(json.dumps({"name":"Studios216","short_name":"Studios216","start_url":"/","scope":"/","icons":[{"src":ICON+"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":ICON+"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#050505","background_color":"#050505","display":"browser"},separators=(",",":"))+"\n",encoding="utf8")

def href(a):
    m=re.search(r'\bhref\s*=\s*["\']([^"\']+)["\']',a,re.I)
    return m.group(1) if m else ""

def role(a):
    x=href(a)
    if x in ("/products/","/es/productos/"):return "products"
    if x in ("/wiki/","/wiki/es/"):return "wiki"
    if x in ("/articles/","/articles/es/","/articles/en/"):return "articles"
    if x in ("/tools/","/es/herramientas/"):
        # Language switches have their own label and must remain intact.
        if re.sub(r"<[^>]+>","",a).strip() in ("English","Español"):return None
        return "tools"
    if x=="/about.html":return "about"
    if x in (CONTACT,"mailto:dentitrace@studios216.com"):return "contact"
    return None

def normalise_navigation(t,rel,wiki):
    m=HEADER.search(t)
    if not m:return t,{"exception":"No institutional header"}
    head=m.group(0).replace('href="/dentitrace/#features"','href="/dentitrace/details.html#features"')
    es=bool(re.search(r'<html\b[^>]*\blang=["\']es(?:["\'-])',t,re.I))
    labels={"products":"Productos" if es else "Products","wiki":"Wiki","articles":"Artículos" if es else "Articles","about":"Acerca de" if es else "About","contact":"Contacto" if es else "Contact"}
    targets={"products":"/es/productos/" if es else "/products/","wiki":"/wiki/es/" if es else "/wiki/","articles":"/articles/es/" if es else "/articles/","about":"/about.html","contact":CONTACT}
    records=[]
    def process(match):
        opening,body,closing=match.groups()
        anchors=ANCHOR.findall(body)
        selected={role(a):a for a in anchors if role(a)}
        # Specialized product/legal navigation remains specialized. Add only the
        # Wiki entry where already expected, and keep any Contact link last.
        general="products" in selected and ("articles" in selected or "about" in selected or rel=="products/index.html")
        if not general:
            if wiki:
                if "wiki" in selected and es:
                    body=body.replace(selected["wiki"],selected["wiki"].replace('href="/wiki/"','href="/wiki/es/"'),1)
                if "wiki" not in selected:
                    link=f'<a href="{targets["wiki"]}" data-wiki-nav="true">Wiki</a>'
                    p=selected.get("products")
                    if p:body=body.replace(p,p+link,1)
                    else:body+=link
            elif "wiki" in selected:body=body.replace(selected["wiki"],"",1)
            if "contact" in selected:
                a=selected["contact"];body=body.replace(a,"",1)+a
            records.append({"type":"specialized","links":[href(a) for a in ANCHOR.findall(body)]})
            return opening+body+closing
        # Keep existing anchor markup, active states, translations, and auxiliary
        # elements. Only reposition the known institutional links.
        # Existing language selector markup is left in place.
        first=next(a for a in anchors if role(a))
        marker="<!--studios216-institutional-navigation-->"
        body=body.replace(first,marker,1)
        for a in anchors:
            if a!=first and role(a):body=body.replace(a,"",1)
        def link(k):
            if k in selected:
                a=selected[k]
                if k=="products" and es:a=a.replace('href="/products/"','href="/es/productos/"')
                if k=="wiki" and es:a=a.replace('href="/wiki/"','href="/wiki/es/"')
                if k=="articles" and es:a=a.replace('href="/articles/"','href="/articles/es/"')
                if k=="about" and not es:a=re.sub(r">About Us</a>",">About</a>",a)
                return a
            active=' aria-current="page"' if k=="wiki" and rel in ("wiki/index.html","wiki/es/index.html") else ""
            return f'<a href="{targets[k]}"{active}>{html.escape(labels[k])}</a>'
        ordered=[k for k in ORDER if k!="wiki" or wiki]
        body=body.replace(marker,"".join(link(k) for k in ordered),1)
        contact_url="mailto:dentitrace@studios216.com" if rel=="dentitrace/index.html" else CONTACT
        contact=selected.get("contact") or f'<a href="{contact_url}">{labels["contact"]}</a>'
        if rel.startswith("dentitrace/"):contact=contact.replace(CONTACT,"mailto:dentitrace@studios216.com")
        body+=contact
        # Use a shared scoped class for missing mobile links and consistent spacing.
        opening=opening[:-1]+' data-studios216-nav="true">'
        records.append({"type":"institutional","links":[href(a) for a in ANCHOR.findall(body)]})
        return opening+body+closing
    head=NAV.sub(process,head)
    head=MOBILE.sub(process,head)
    # A single institutional menu must remain visible on narrow screens.
    if len(records)==1 and records[0]["type"]=="institutional":
        head=re.sub(r'(<nav\b[^>]*class=")hidden md:flex\b',r'\1flex',head,count=1)
    if not records and wiki:
        head=head[:-9]+f'<a href="{targets["wiki"]}" data-wiki-nav="true">Wiki</a></header>'
        records.append({"type":"minimal","links":[targets["wiki"]]})
    out=t[:m.start()]+head+t[m.end():]
    if any(x["type"]=="institutional" for x in records):
        out=out.replace("</head>",'<link rel="stylesheet" href="/assets/css/site-identity.css" data-studios216-nav-style="v1"></head>',1)
    return out,{"navigation":records}

def apply_identity(source:Path,dest:Path,wiki=False):
    generate_icons(source,dest)
    coverage={}
    for p in sorted(dest.rglob("*.html")):
        rel=p.relative_to(dest).as_posix()
        t=p.read_text(encoding="utf8")
        head=HEAD.search(t)
        if not head:raise ValueError(f"{rel}: missing head")
        tags=re.findall(r"<link\b[^>]*>",head[0],re.I)
        def is_icon(a):return bool(re.search(r'\brel=["\'](?:shortcut )?icon["\']',a,re.I))
        # Preserve explicit product brand icons; use one institutional family elsewhere.
        product=next((href(a) for a in tags if is_icon(a) and href(a) in ("/dentitrace/assets/logo.webp","/assets/logo.jpg")),None)
        before=[href(a) for a in tags if is_icon(a)]
        if product:
            icon=product
        else:
            h=head[0]
            for tag in tags:
                if is_icon(tag) or re.search(r'\brel=["\'](?:apple-touch-icon|manifest)["\']',tag,re.I):h=h.replace(tag,"",1)
            markup=f'<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{ICON}/favicon-32.png"><link rel="icon" type="image/png" sizes="48x48" href="{ICON}/favicon-48.png"><link rel="apple-touch-icon" sizes="180x180" href="{ICON}/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">'
            if not re.search(r'<meta\b[^>]*name=["\']theme-color["\']',h,re.I):markup+='<meta name="theme-color" content="#050505">'
            h=h.replace("</head>",markup+"</head>",1)
            t=t[:head.start()]+h+t[head.end():]
            icon=ICON+"/favicon-32.png"
        if rel in ("tools/index.html","es/herramientas/index.html"):
            h=HEAD.search(t)
            markup=h[0].replace('content="https://studios216.com/assets/logo.jpg"','content="https://studios216.com/assets/studio_logo.jpeg"')
            t=t[:h.start()]+markup+t[h.end():]
        t,nav=normalise_navigation(t,rel,wiki)
        p.write_text(t,encoding="utf8",newline="\n")
        coverage[rel]={"previous_icons":before,"icon":icon,**nav}
    return coverage
