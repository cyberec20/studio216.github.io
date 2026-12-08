#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
META_DIR = ROOT / "content" / "articles" / "meta"
TEMPLATE = ROOT / "templates" / "article.html"
INDEX_TEMPLATE = ROOT / "templates" / "articles-index.html"
POSTS_JSON = ROOT / "articles" / "posts.json"
SITEMAP = ROOT / "sitemap.xml"
SITE_CONFIG = ROOT / "data" / "site.json"
LEGACY_POSTS_JSON = ROOT / "data" / "legacy_articles.json"
SITEMAP_CONFIG = ROOT / "data" / "sitemap.json"
PRODUCT_PROMOTIONS_CONFIG = ROOT / "data" / "product-promotions.json"

VALID_LANGS = {"es", "en"}
VALID_STATUS = {"draft", "ready", "published"}

class BuildError(RuntimeError):
    pass

def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))

def parse_iso(value: str | None, field: str, source: Path) -> None:
    if not value:
        raise BuildError(f"{source}: missing {field}")
    try:
        date.fromisoformat(value)
    except ValueError as exc:
        raise BuildError(f"{source}: invalid {field}: {value}") from exc

def validate_version(meta_path: Path, lang: str, version: dict, published: bool, promotion_catalog: dict) -> None:
    if lang not in VALID_LANGS:
        raise BuildError(f"{meta_path}: unsupported language {lang}")
    for key in ("slug", "title", "description", "source", "topics"):
        if not version.get(key):
            raise BuildError(f"{meta_path}: {lang}.{key} is required")
    for key in ("seo_title", "seo_description"):
        if key in version and (not isinstance(version[key], str) or not version[key].strip()):
            raise BuildError(f"{meta_path}: {lang}.{key} must be nonempty text")
    source = ROOT / version["source"]
    if not source.exists():
        raise BuildError(f"{meta_path}: source not found: {version['source']}")
    if published:
        parse_iso(version.get("published"), f"{lang}.published", meta_path)
        parse_iso(version.get("updated"), f"{lang}.updated", meta_path)
        for key in ("hero", "hero_alt", "og_image"):
            if not version.get(key):
                raise BuildError(f"{meta_path}: published {lang}.{key} is required")
        hero = version.get("hero")
        if isinstance(hero, str) and hero.startswith("/") and not (ROOT / hero.lstrip("/")).exists():
            raise BuildError(f"{meta_path}: published {lang}.hero asset not found: {hero}")
        og_image = str(version.get("og_image") or "")
        parsed_og_image = urlparse(og_image)
        if parsed_og_image.scheme != "https" or parsed_og_image.netloc != "studios216.com":
            raise BuildError(f"{meta_path}: published {lang}.og_image must be an absolute https://studios216.com URL")
        editorial = version.get("editorial") or {}
        ddc = editorial.get("desire_driven_copy") or {}
        if editorial.get("profile") != "thought-leadership":
            raise BuildError(f"{meta_path}: published {lang} version requires profile=thought-leadership")
        if ddc.get("status") != "passed":
            raise BuildError(f"{meta_path}: published {lang} version requires Desire-Driven Copy status=passed")
        for report_key in ("report", "full_report"):
            report = ddc.get(report_key)
            if not report or not (ROOT / report).exists():
                raise BuildError(f"{meta_path}: published {lang} version requires existing {report_key}")
        if editorial.get("seo_review") != "passed":
            raise BuildError(f"{meta_path}: published {lang} version requires seo_review=passed")
        if editorial.get("punctuation_review") != "passed":
            raise BuildError(f"{meta_path}: published {lang} version requires punctuation_review=passed")
        if editorial.get("human_read_aloud_review") != "passed":
            raise BuildError(f"{meta_path}: published {lang} version requires human_read_aloud_review=passed")
        if editorial.get("human_approval") != "approved":
            raise BuildError(f"{meta_path}: published {lang} version requires human_approval=approved")
    if "promotion" in version:
        raise BuildError(f"{meta_path}: {lang}.promotion is legacy; use {lang}.promotions[]")
    promotions = version.get("promotions")
    if promotions is not None:
        if not isinstance(promotions, list):
            raise BuildError(f"{meta_path}: {lang}.promotions must be an array")
        policy = promotion_catalog.get("policy") or {}
        minimum = int(policy.get("min_per_configured_article", 1))
        maximum = int(policy.get("max_per_article", 3))
        if not minimum <= len(promotions) <= maximum:
            raise BuildError(
                f"{meta_path}: {lang}.promotions must contain between {minimum} and {maximum} items"
            )
        products = promotion_catalog.get("products") or {}
        seen_products: set[str] = set()
        for index, promotion in enumerate(promotions, 1):
            if not isinstance(promotion, dict):
                raise BuildError(f"{meta_path}: {lang}.promotions[{index}] must be an object")
            product_id = str(promotion.get("product_id") or "")
            if not product_id:
                raise BuildError(f"{meta_path}: {lang}.promotions[{index}].product_id is required")
            if product_id in seen_products:
                raise BuildError(f"{meta_path}: {lang}.promotions contains duplicate product_id={product_id}")
            seen_products.add(product_id)
            product = products.get(product_id)
            if not isinstance(product, dict):
                raise BuildError(f"{meta_path}: {lang}.promotions[{index}] references unknown product_id={product_id}")
            if product.get("status") != "active":
                raise BuildError(f"{meta_path}: {lang}.promotions[{index}] references inactive product_id={product_id}")
            locale = (product.get("locales") or {}).get(lang)
            if not isinstance(locale, dict):
                raise BuildError(f"{meta_path}: product {product_id} has no {lang} locale")
            for key in ("name", "image"):
                if not product.get(key):
                    raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: products.{product_id}.{key} is required")
            for key in ("href", "image_alt", "eyebrow", "cta"):
                if not locale.get(key):
                    raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: products.{product_id}.locales.{lang}.{key} is required")
            for key in ("title", "body"):
                if not promotion.get(key):
                    raise BuildError(f"{meta_path}: {lang}.promotions[{index}].{key} is required")
            href = str(locale["href"])
            if not href.startswith("/"):
                raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: products.{product_id}.locales.{lang}.href must be internal")
            landing = ROOT / href.lstrip("/")
            if href.endswith("/"):
                landing = landing / "index.html"
            if not landing.exists():
                raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: product landing not found for {product_id}/{lang}: {href}")
            promo_image = str(product["image"])
            if not promo_image.startswith("/"):
                raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: products.{product_id}.image must be an internal asset path")
            if not (ROOT / promo_image.lstrip("/")).exists():
                raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: product image not found: {promo_image}")

def metadata_files() -> list[Path]:
    return sorted(p for p in META_DIR.glob("*.json") if p.is_file())

def load_product_promotion_catalog() -> dict:
    if not PRODUCT_PROMOTIONS_CONFIG.exists():
        raise BuildError(f"Product promotion registry not found: {PRODUCT_PROMOTIONS_CONFIG}")
    catalog = load_json(PRODUCT_PROMOTIONS_CONFIG)
    if catalog.get("schema_version") != "1.0":
        raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: unsupported schema_version")
    if not isinstance(catalog.get("products"), dict):
        raise BuildError(f"{PRODUCT_PROMOTIONS_CONFIG}: products must be an object")
    return catalog


def load_metadata(promotion_catalog: dict | None = None) -> list[tuple[Path, dict]]:
    if promotion_catalog is None:
        promotion_catalog = load_product_promotion_catalog()
    loaded = []
    for path in metadata_files():
        data = load_json(path)
        if data.get("status") not in VALID_STATUS:
            raise BuildError(f"{path}: invalid status")
        if not data.get("id") or not data.get("translation_key"):
            raise BuildError(f"{path}: id and translation_key are required")
        versions = data.get("versions") or {}
        if not versions:
            raise BuildError(f"{path}: at least one language version is required")
        published = data["status"] == "published"
        for lang, version in versions.items():
            validate_version(path, lang, version, published, promotion_catalog)
        loaded.append((path, data))
    return loaded

def _merge_html_attr(attrs: str, name: str, value: str) -> str:
    pattern = rf"""\b{re.escape(name)}=["']([^"']*)["']"""
    match = re.search(pattern, attrs, flags=re.I)
    if match:
        values = match.group(1).split()
        for item in value.split():
            if item not in values:
                values.append(item)
        replacement = f'{name}="' + " ".join(values) + '"'
        return attrs[:match.start()] + replacement + attrs[match.end():]
    return attrs.rstrip() + f' {name}="{value}"'


def decorate_external_links(rendered: str) -> str:
    pattern = re.compile(
        r"""<a\b(?P<attrs>[^>]*\bhref=["'](?P<href>https?://[^"']+)["'][^>]*)>""",
        flags=re.I,
    )

    def replace(match: re.Match[str]) -> str:
        href = html.unescape(match.group("href"))
        host = (urlparse(href).hostname or "").lower()
        if host in {"studios216.com", "www.studios216.com"}:
            return match.group(0)
        attrs = _merge_html_attr(match.group("attrs"), "class", "editorial-link")
        attrs = _merge_html_attr(attrs, "rel", "noopener")
        return "<a" + attrs + ">"

    return pattern.sub(replace, rendered)


def markdown_to_html(source: Path) -> str:
    try:
        import markdown
    except ImportError as exc:
        raise BuildError("Python-Markdown is required for build mode. Run: pip install -r requirements-editorial.txt") from exc
    text = source.read_text(encoding="utf-8")
    text = re.sub(r"\A#\s+[^\n]+\n+", "", text, count=1)
    text = re.sub(r"(?<![<(])(https://[^\s)]+)", r"<\1>", text)
    rendered = markdown.markdown(text, extensions=["extra", "sane_lists", "smarty"])
    return decorate_external_links(rendered)

def reading_time(source: Path, lang: str) -> str:
    text = source.read_text(encoding="utf-8")
    words = len(re.findall(r"\b\w+\b", text, flags=re.UNICODE))
    minutes = max(1, round(words / 220))
    return f"{minutes} min de lectura" if lang == "es" else f"{minutes} min read"

def replace_tokens(template: str, values: dict[str, str]) -> str:
    out = template
    for key, value in values.items():
        out = out.replace("{{" + key + "}}", value)
    unresolved = re.findall(r"\{\{[A-Z0-9_]+\}\}", out)
    if unresolved:
        raise BuildError(f"Unresolved template tokens: {', '.join(sorted(set(unresolved)))}")
    return out

def public_url(lang: str, slug: str) -> str:
    return f"https://studios216.com/articles/{lang}/{slug}/"

def load_legacy_posts() -> list[dict]:
    if not LEGACY_POSTS_JSON.exists():
        return []
    data = load_json(LEGACY_POSTS_JSON)
    if not isinstance(data, list):
        raise BuildError("data/legacy_articles.json must contain a JSON array")
    return data

def optional_link_sections(site: dict) -> tuple[str, str]:
    explore_items = []
    for item in site.get("navigation", {}).get("future_editorial", []):
        if item.get("enabled") and item.get("href") and item.get("label"):
            explore_items.append(f'<a class="block" href="{html.escape(item["href"], quote=True)}">{html.escape(item["label"])}</a>')
    explore = ""
    if explore_items:
        explore = '<div class="mt-6"><p class="text-xs uppercase tracking-[.16em] text-gray-600 mb-2">Explore</p><div class="space-y-2 text-sm">' + "".join(explore_items) + "</div></div>"
    social_items = []
    for label, href in site.get("founder", {}).get("social", {}).items():
        if href:
            social_items.append(f'<a class="block" rel="me noopener" href="{html.escape(href, quote=True)}">{html.escape(label.title())}</a>')
    social = ""
    if social_items:
        social = '<div class="mt-6"><p class="text-xs uppercase tracking-[.16em] text-gray-600 mb-2">Social</p><div class="space-y-2 text-sm">' + "".join(social_items) + "</div></div>"
    return explore, social

def resolve_promotions(version: dict, lang: str, promotion_catalog: dict) -> list[dict]:
    resolved: list[dict] = []
    products = promotion_catalog.get("products") or {}
    for promotion in version.get("promotions") or []:
        product_id = str(promotion["product_id"])
        product = products[product_id]
        locale = product["locales"][lang]
        resolved.append({
            "product_id": product_id,
            "product_name": product["name"],
            "href": locale["href"],
            "image": product["image"],
            "image_alt": locale["image_alt"],
            "eyebrow": promotion.get("eyebrow") or locale["eyebrow"],
            "title": promotion["title"],
            "body": promotion["body"],
            "cta": promotion.get("cta") or locale["cta"],
        })
    return resolved


def render_product_promo(promo: dict) -> str:
    analytics_placement = "article_related_tool"
    attrs = (
        f'data-analytics-impression="product_impression" '
        f'data-product-id="{html.escape(str(promo["product_id"]), quote=True)}" '
        f'data-product-name="{html.escape(str(promo["product_name"]), quote=True)}" '
        f'data-analytics-placement="{analytics_placement}" '
        f'data-analytics-destination="{html.escape(str(promo["href"]), quote=True)}"'
    )
    link_attrs = (
        f'data-analytics-event="product_click" '
        f'data-product-id="{html.escape(str(promo["product_id"]), quote=True)}" '
        f'data-product-name="{html.escape(str(promo["product_name"]), quote=True)}" '
        f'data-analytics-placement="{analytics_placement}" '
        f'data-analytics-destination="{html.escape(str(promo["href"]), quote=True)}"'
    )
    return (
        f'<aside class="article-product-promo article-product-promo--rail border border-blue-400/30 '
        f'rounded-2xl bg-slate-900/80 p-4 shadow-xl" {attrs} '
        f'aria-label="{html.escape(str(promo["product_name"]), quote=True)}">'
        f'<div class="article-product-promo__header flex items-start gap-3 mb-3">'
        f'<img class="article-product-promo__image w-14 h-14 lg:w-16 lg:h-16 flex-none rounded-xl '
        f'object-cover border border-white/10" src="{html.escape(str(promo["image"]), quote=True)}" '
        f'alt="{html.escape(str(promo["image_alt"]), quote=True)}" width="72" height="72" loading="lazy" decoding="async">'
        f'<div class="article-product-promo__heading min-w-0">'
        f'<p class="article-product-promo__eyebrow">{html.escape(str(promo["eyebrow"]))}</p>'
        f'<h3>{html.escape(str(promo["title"]))}</h3>'
        f'</div></div>'
        f'<p class="article-product-promo__body">{html.escape(str(promo["body"]))}</p>'
        f'<a class="article-product-promo__cta" href="{html.escape(str(promo["href"]), quote=True)}" {link_attrs}>'
        f'{html.escape(str(promo["cta"]))} <span aria-hidden="true">→</span></a></aside>'
    )


def render_product_promos(version: dict, lang: str, promotion_catalog: dict) -> str:
    return "\n        ".join(
        render_product_promo(promo)
        for promo in resolve_promotions(version, lang, promotion_catalog)
    )


def render_article(meta: dict, lang: str, version: dict, site: dict, promotion_catalog: dict) -> dict:
    template = TEMPLATE.read_text(encoding="utf-8")
    source = ROOT / version["source"]
    versions = meta["versions"]
    alternates, switch = [], []
    for alt_lang in sorted(versions):
        alt_version = versions[alt_lang]
        alt_url = public_url(alt_lang, alt_version["slug"])
        alternates.append(f'  <link rel="alternate" hreflang="{alt_lang}" href="{html.escape(alt_url)}">')
        label = "Español" if alt_lang == "es" else "English"
        alt_path = f"/articles/{alt_lang}/{alt_version['slug']}/"
        switch.append(f'<span class="active" lang="{alt_lang}" aria-current="page">{label}</span>' if alt_lang == lang else f'<a href="{html.escape(alt_path, quote=True)}" lang="{alt_lang}" hreflang="{alt_lang}">{label}</a>')
    configured_default = str(site.get("discoverability", {}).get("article_x_default_language") or "en")
    default_lang = configured_default if configured_default in versions else next(iter(versions))
    default_url = public_url(default_lang, versions[default_lang]["slug"])
    alternates.append(f'  <link rel="alternate" hreflang="x-default" href="{html.escape(default_url)}">')

    labels = {
        "es": {"about":"Acerca de","articles":"Artículos","written":"Escrito por","about_franklin":"Sobre Franklin"},
        "en": {"about":"About","articles":"Articles","written":"Written by","about_franklin":"About Franklin"},
    }[lang]
    url = public_url(lang, version["slug"])
    founder = site["founder"]
    seo_title = version.get("seo_title", version["title"])
    seo_description = version.get("seo_description", version["description"])
    json_ld = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "@id": url + "#article",
        "url": url,
        "isPartOf": {"@id": str(site["site"]["url"]).rstrip("/") + "/#website"},
        "headline": version["title"],
        "description": seo_description,
        "image": version["og_image"],
        "datePublished": version["published"],
        "dateModified": version["updated"],
        "inLanguage": lang,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author": {"@type": "Person", "@id": founder["id"], "name": founder["name"], "url": founder["url"]},
        "publisher": {"@type": "Organization", "@id": site["organization"]["id"], "name": site["organization"]["name"], "url": site["organization"]["url"]},
    }
    hero_block = ""
    if version.get("show_hero", True):
        hero_src = version["hero"]
        hero_width = int(version.get("hero_width", 760))
        hero_height = int(version.get("hero_height", 428))
        hero_caption = str(version.get("hero_caption") or "").strip()
        caption_html = f'<figcaption>{html.escape(hero_caption)}</figcaption>' if hero_caption else ""
        hero_block = f'<figure class="article-hero"><img src="{html.escape(hero_src, quote=True)}" alt="{html.escape(version["hero_alt"], quote=True)}" width="{hero_width}" height="{hero_height}" loading="eager" decoding="async">{caption_html}</figure>'
    explore_links, social_links = optional_link_sections(site)
    article_body = markdown_to_html(source)
    rail_promo = render_product_promos(version, lang, promotion_catalog)
    rendered = replace_tokens(template, {
        "HTML_LANG": lang,
        "PAGE_TITLE": html.escape(seo_title + " | Studios 216"),
        "META_DESCRIPTION": html.escape(seo_description, quote=True),
        "CANONICAL": html.escape(url, quote=True),
        "HREFLANG_LINKS": "\n".join(alternates),
        "OG_TITLE": html.escape(version["title"], quote=True),
        "OG_IMAGE": html.escape(version["og_image"], quote=True),
        "OG_IMAGE_ALT": html.escape(version["hero_alt"], quote=True),
        "AUTHOR_URL": html.escape(founder["url"], quote=True),
        "PUBLISHED": version["published"],
        "MODIFIED": version["updated"],
        "JSON_LD": json.dumps(json_ld, ensure_ascii=False, separators=(",", ":")),
        "NAV_ABOUT": labels["about"],
        "NAV_ARTICLES": labels["articles"],
        "NAV_ARTICLES_URL": "/articles/" + lang + "/",
        "WRITTEN_BY": labels["written"],
        "ABOUT_FRANKLIN": labels["about_franklin"],
        "EXPLORE_LINKS": explore_links,
        "SOCIAL_LINKS": social_links,
        "LANGUAGE_SWITCH": ('<div class="language-switch" aria-label="' + ("Idioma del artículo" if lang == "es" else "Article language") + '">' + "".join(switch) + "</div>") if len(switch) > 1 else "",
        "NAV_ARIA": "Navegación principal" if lang == "es" else "Main navigation",
        "NAV_PRODUCTS": "Productos" if lang == "es" else "Products",
        "TOPICS": html.escape(" · ".join(version.get("topics") or [])),
        "ARTICLE_TITLE": html.escape(version["title"]),
        "ARTICLE_DESCRIPTION": html.escape(version["description"], quote=True),
        "DATE_LINE": html.escape(version["updated"]),
        "READING_TIME": reading_time(source, lang),
        "HERO_BLOCK": hero_block,
        "ARTICLE_BODY": article_body,
    })
    if rail_promo:
        rail_marker = '        </div>\n      </aside>'
        if rendered.count(rail_marker) != 1:
            raise BuildError("Article template rail marker changed; cannot insert product promotion safely")
        rendered = rendered.replace(rail_marker, '        </div>\n        ' + rail_promo + '\n      </aside>', 1)
    target = ROOT / "articles" / lang / version["slug"] / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    return {
        "id": meta["id"], "translation_key": meta["translation_key"], "lang": lang,
        "title": version["title"], "description": version["description"],
        "url": f"/articles/{lang}/{version['slug']}/", "date": version["updated"],
        "topics": version.get("topics") or [], "topic_ids": version.get("topic_ids") or [],
        "cover": version.get("listing_cover", version["hero"]), "cover_alt": version["hero_alt"],
        "reading_time": reading_time(source, lang),
    }

def render_index_cards(posts: list[dict]) -> str:
    cards: list[str] = []
    for post in posts:
        topics = [str(item) for item in (post.get("topics") or [])]
        topic_attr = "||".join(topics)
        lang = str(post.get("lang") or "")
        lang_label = "ES" if lang == "es" else "EN"
        url = html.escape(str(post.get("url") or ""), quote=True)
        cover = str(post.get("cover") or "")
        cover_alt = html.escape(str(post.get("cover_alt") or ""), quote=True)
        title = html.escape(str(post.get("title") or ""))
        description = html.escape(str(post.get("description") or ""))
        date_value = html.escape(str(post.get("date") or ""))
        reading = html.escape(str(post.get("reading_time") or ""))
        attrs = (
            f'data-lang="{html.escape(lang, quote=True)}" '
            f'data-topics="{html.escape(topic_attr, quote=True)}"'
        )
        image = ""
        if cover:
            image = (
                f'<img src="{html.escape(cover, quote=True)}" alt="{cover_alt}" '
                'width="120" height="68" loading="lazy" class="article-list-cover">'
            )
        pills = "".join(
            f'<span class="topic-pill">{html.escape(topic)}</span>' for topic in topics
        )
        cards.append(
            f'<a class="article-list-card" href="{url}" {attrs}>'
            f'{image}<div class="article-list-body">'
            f'<p class="text-xs uppercase tracking-wider text-blue-400">{lang_label} · {date_value} · {reading}</p>'
            f'<h2 class="text-xl font-bold text-white mt-2">{title}</h2>'
            f'<p class="text-gray-400 mt-2">{description}</p>'
            f'<div class="topic-pills mt-4">{pills}</div>'
            '</div></a>'
        )
    return "".join(cards)


def render_topic_options(posts: list[dict], all_label: str) -> str:
    labels = sorted(
        {str(topic) for post in posts for topic in (post.get("topics") or [])},
        key=str.casefold,
    )
    options = [f'<option value="">{html.escape(all_label)}</option>']
    options.extend(
        f'<option value="{html.escape(label, quote=True)}">{html.escape(label)}</option>'
        for label in labels
    )
    return "".join(options)


def render_indexes(posts: list[dict], site: dict) -> None:
    template = INDEX_TEMPLATE.read_text(encoding="utf-8")
    hreflang_links = '<link rel="alternate" hreflang="es" href="https://studios216.com/articles/es/">\n  <link rel="alternate" hreflang="en" href="https://studios216.com/articles/en/">\n  <link rel="alternate" hreflang="x-default" href="https://studios216.com/articles/">'
    pages = [
      (ROOT/"articles"/"index.html","en","Articles on AI, Engineering & Applied Knowledge | Studios 216","Explore English-language articles on AI agents, software engineering, electrical engineering, data and communication, grounded in practical projects.","https://studios216.com/articles/","Ideas worth developing in full.","Long-form thinking on AI systems, engineering, software, data and communication.","en","All articles","Search articles","All topics"),
      (ROOT/"articles"/"es"/"index.html","es","Artículos de IA e ingeniería en español | Studios 216","Artículos en español sobre agentes de IA, desarrollo de software, ingeniería eléctrica, datos y comunicación basados en proyectos reales.","https://studios216.com/articles/es/","Artículos","Ideas sobre IA, ingeniería, software, datos y comunicación, desarrolladas en profundidad.","es","Todos los artículos","Buscar artículos","Todos los temas"),
      (ROOT/"articles"/"en"/"index.html","en","English Articles on AI & Engineering | Studios 216","Read English articles on AI-assisted development, engineering, electrical calculations, data and communication, grounded in project experience.","https://studios216.com/articles/en/","Articles","Long-form ideas on AI, engineering, software, data and communication.","en","All articles","Search articles","All topics"),
    ]
    for path, lang, title, desc, canonical, heading, intro, filter_lang, all_label, search_label, topics_label in pages:
        page_posts = posts if not filter_lang else [p for p in posts if p["lang"] == filter_lang]
        page_robots = "index, follow" if page_posts else "noindex, follow"
        language_filters = '<div class="language-switch" aria-label="' + ("Idioma de los artículos" if lang == "es" else "Article language") + '">' + ('<a href="/articles/en/" lang="en" hreflang="en">English</a><span class="active" aria-current="page" lang="es">Español</span>' if lang == "es" else '<span class="active" aria-current="page" lang="en">English</span><a href="/articles/es/" lang="es" hreflang="es">Español</a>') + '</div>'
        base_url = str(site["site"]["url"]).rstrip("/")
        json_ld = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "@id": canonical + "#collection",
            "url": canonical,
            "name": title,
            "description": desc,
            "inLanguage": lang,
            "isPartOf": {"@id": base_url + "/#website"},
            "publisher": {"@id": site["organization"]["id"]},
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(page_posts),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": index,
                        "url": base_url + str(post["url"]),
                        "name": post["title"],
                    }
                    for index, post in enumerate(page_posts, 1)
                ],
            },
        }
        rendered = replace_tokens(template, {
            "HTML_LANG":lang,"PAGE_TITLE":html.escape(title),"META_DESCRIPTION":html.escape(desc,quote=True),
            "ROBOTS":page_robots,"CANONICAL":canonical,"HREFLANG_LINKS":hreflang_links,
            "JSON_LD":json.dumps(json_ld, ensure_ascii=False, separators=(",", ":")),
            "HEADING":html.escape(heading),"INTRO":html.escape(intro),"FILTER_LANG_JSON":json.dumps(filter_lang),
            "LANGUAGE_FILTERS":language_filters,"NAV_ARIA":"Navegaci\u00f3n principal" if lang=="es" else "Main navigation","NAV_ARTICLES_URL":"/articles/"+lang+"/","NAV_ARTICLES":"Artículos" if lang=="es" else "Articles","NAV_PRODUCTS":"Productos" if lang=="es" else "Products","NAV_ABOUT":"Acerca de" if lang=="es" else "About","INDEX_EYEBROW":"Artículos de Studios216" if lang=="es" else "Studios216 Articles","FILTER_ARIA":"Filtros de artículos" if lang=="es" else "Article filters","PAGINATION_ARIA":"Páginas de artículos" if lang=="es" else "Article pages","SEARCH_PLACEHOLDER":html.escape(search_label,quote=True),
            "PREVIOUS_PAGE_LABEL":"Página anterior" if lang=="es" else "Previous page","NEXT_PAGE_LABEL":"Página siguiente" if lang=="es" else "Next page",
            "ALL_TOPICS_LABEL":html.escape(topics_label),"ALL_TOPICS_LABEL_JSON":json.dumps(topics_label, ensure_ascii=False),
            "TOPIC_OPTIONS":render_topic_options(page_posts, topics_label),
            "ARTICLE_CARDS":render_index_cards(page_posts),"EMPTY_STATE":html.escape("No se encontraron artículos." if lang=="es" else "No articles found."),
        })
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(rendered, encoding="utf-8")

def _append_sitemap_entry(root: ET.Element, ns: str, entry: dict) -> None:
    loc = str(entry.get("loc") or "")
    if not loc.startswith("https://studios216.com/"):
        raise BuildError(f"Invalid sitemap URL: {loc}")
    node = ET.SubElement(root, ns + "url")
    ET.SubElement(node, ns + "loc").text = loc
    for key in ("lastmod", "changefreq", "priority"):
        value = entry.get(key)
        if value is not None and value != "":
            if key == "lastmod":
                try:
                    date.fromisoformat(str(value))
                except ValueError as exc:
                    raise BuildError(f"Invalid sitemap lastmod for {loc}: {value}") from exc
            ET.SubElement(node, ns + key).text = str(value)


def update_sitemap(posts: list[dict]) -> None:
    config = load_json(SITEMAP_CONFIG)
    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ns = "{" + namespace + "}"
    ET.register_namespace("", namespace)
    root = ET.Element(ns + "urlset")

    seen: set[str] = set()
    entries: list[dict] = []

    for entry in config.get("static", []):
        entries.append(dict(entry))

    generated_posts = [
        post for post in posts
        if str(post.get("url") or "").startswith("/articles/")
    ]

    if generated_posts:
        latest = max(str(post["date"]) for post in generated_posts)
        for hub in config.get("article_hubs", []):
            item = dict(hub)
            item["lastmod"] = latest
            entries.append(item)

        article_priority = str(config.get("article_priority") or "0.8")
        for post in sorted(generated_posts, key=lambda item: str(item.get("url") or "")):
            entries.append({
                "loc": "https://studios216.com" + str(post["url"]),
                "lastmod": str(post["date"]),
                "priority": article_priority,
            })

    for entry in entries:
        loc = str(entry.get("loc") or "")
        if loc in seen:
            raise BuildError(f"Duplicate sitemap URL: {loc}")
        seen.add(loc)
        _append_sitemap_entry(root, ns, entry)

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    SITEMAP.write_bytes(xml + b"\n")

def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true",help="Validate article metadata without writing output")
    args=parser.parse_args()
    site=load_json(SITE_CONFIG)
    promotion_catalog=load_product_promotion_catalog()
    loaded=load_metadata(promotion_catalog)
    if args.check:
        print(f"Editorial metadata check passed ({len(loaded)} article families).")
        return 0
    posts=load_legacy_posts()
    for _,meta in loaded:
        if meta["status"]!="published":
            continue
        for lang in sorted(meta["versions"]):
            version = meta["versions"][lang]
            posts.append(render_article(meta,lang,version,site,promotion_catalog))
    posts.sort(key=lambda p:p["date"],reverse=True)
    POSTS_JSON.write_text(json.dumps(posts,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    render_indexes(posts,site)
    update_sitemap(posts)
    print(f"Built {len(posts)} published article versions.")
    return 0

if __name__=="__main__":
    try:
        raise SystemExit(main())
    except (BuildError,json.JSONDecodeError) as exc:
        print(f"Article build failed: {exc}",file=sys.stderr)
        raise SystemExit(1)
