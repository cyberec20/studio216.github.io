#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

parser = argparse.ArgumentParser(description="Validate the explicit GitHub Pages publication boundary.")
parser.add_argument("--root", default="_site", help="Built public-site root to inspect.")
parser.add_argument(
    "--config",
    default=str(REPO_ROOT / "data" / "public_site.json"),
    help="Public-site whitelist JSON.",
)
parser.add_argument(
    "--require-nojekyll",
    action="store_true",
    help="Require .nojekyll for an explicitly built, non-Jekyll Pages artifact.",
)
wiki_mode = parser.add_mutually_exclusive_group()
wiki_mode.add_argument("--publish-wiki", action="store_true", help="Validate the approved Wiki publication artifact.")
wiki_mode.add_argument("--wiki-candidate", action="store_true", help="Validate explicit offline candidate only.")
wiki_mode.add_argument("--wiki-wattswise-candidate", action="store_true", help="Validate isolated combined review candidate.")
args = parser.parse_args()
from wiki_projects import PROJECTS, selected_projects
projects=selected_projects(args.wiki_wattswise_candidate)
include_wiki=args.wiki_candidate or args.publish_wiki or args.wiki_wattswise_candidate

root = Path(args.root).resolve()
config_path = Path(args.config).resolve()

errors: list[str] = []

forbidden_roots = {
    ".github",
    "content",
    "data",
    "editorial",
    "scripts",
    "templates",
}

required_files = {
    "index.html",
    "about.html",
    "privacy.html",
    "about/founder/index.html",
    "email-motivacion-hipnotica/index.html",
    "email-hypnotic-motivation/index.html",
    "lenny-the-little-sea-lion-learns-kindness/index.html",
    "lenny-the-little-sea-lion-learns-kindness/es/index.html",
    "diffdocs/index.html",
    "diffdocs/es/index.html",
    "dentitrace/index.html",
    "dentitrace/es/index.html",
    "dentitrace/details.html",
    "dentitrace/faq.html",
    "dentitrace/pricing.html",
    "dentitrace/privacy.html",
    "dentitrace/terms.html",
    "dentitrace/refund-policy.html",
    "dentitrace/assets/site.css",
    "dentitrace/assets/logo.webp",
    "dentitrace/assets/monthly.webp",
    "dentitrace/assets/annual.webp",
    "dentitrace/assets/lifetime.webp",
    "maxima-relajacion/index.html",
    "maxima-relajacion/es/index.html",
    "impulsador-confianza-hipnotica/index.html",
    "impulsador-confianza-hipnotica/es/index.html",
    "articles/index.html",
    "articles/es/index.html",
    "articles/en/index.html",
    "tools/index.html",
    "tools/data-visualization/checklist/index.html",
    "es/herramientas/visualizacion-datos/index.html",
    "assets/visual-quality-lab/app.js",
    "assets/visual-quality-lab/handoff.js",
    "assets/visual-quality-lab/rules.js",
    "assets/visual-quality-lab/lab.css",
    "favicon.ico",
    "site.webmanifest",
    "assets/identity/favicon-32.png",
    "assets/identity/favicon-48.png",
    "assets/identity/apple-touch-icon.png",
    "assets/identity/icon-192.png",
    "assets/css/site-identity.css",
    "robots.txt",
    "sitemap.xml",
    "CNAME",
}
if args.require_nojekyll:
    required_files.add(".nojekyll")

if not config_path.exists():
    errors.append(f"public-site config not found: {config_path}")
    config = {}
else:
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid public-site config: {exc}")
        config = {}

allowed_top_level = set(config.get("root_files") or [])
allowed_top_level.update(config.get("directories") or [])
allowed_top_level.update(config.get("generated_files") or [])
if include_wiki:
    allowed_top_level.add("wiki")
    required_files.update({"wiki/index.html","wiki/assets/wiki.css","wiki/assets/wiki.js"})
    required_files.update("wiki/"+p+"/index.html" for p in projects)
excluded_names = set(config.get("excluded_names") or [])
excluded_suffixes = tuple(config.get("excluded_suffixes") or [])

if not root.exists():
    errors.append(f"{root}: built site root does not exist")
else:
    actual_top_level = {path.name for path in root.iterdir()}
    unexpected_top_level = sorted(actual_top_level - allowed_top_level)
    for name in unexpected_top_level:
        errors.append(f"unexpected top-level public artifact entry: {name}")

    for name in sorted(forbidden_roots):
        if (root / name).exists():
            errors.append(f"{name} must not be present in the public Pages artifact")

    for name in sorted(required_files):
        if not (root / name).exists():
            errors.append(f"{name} is required in the public Pages artifact")

    if include_wiki:
        from html.parser import HTMLParser
        class WikiLinks(HTMLParser):
            def __init__(self):
                super().__init__(convert_charrefs=True)
                self.links = []
                self.footer_links = []
                self.footer_text = []
                self.in_footer = False
            def handle_starttag(self, tag, attrs):
                if tag == "footer": self.in_footer = True
                if tag == "a":
                    href = dict(attrs).get("href", "")
                    self.links.append(href)
                    if self.in_footer: self.footer_links.append(href)
            def handle_endtag(self, tag):
                if tag == "footer": self.in_footer = False
            def handle_data(self, data):
                if self.in_footer: self.footer_text.append(data)
        actual_projects={p.name for p in (root/"wiki").iterdir() if p.is_dir() and p.name!="assets"}
        if actual_projects!=set(projects): errors.append("Wiki project inventory differs from approved selection")
        from build_wiki_preview import load_documents
        expected_wiki={"wiki/index.html","wiki/llms.txt","wiki/assets/wiki.css","wiki/assets/wiki.js"}
        for project in projects:
            prefix="wiki/"+project+"/"
            expected_wiki.update(prefix+x for x in ("search-index.js","llms.txt","llms-full.txt","docs/llms.txt","decisions/llms.txt","engineering/llms.txt"))
            for key,doc in load_documents(project).items():
                rel=doc["url"].lstrip("/")
                expected_wiki.add(rel+"index.html" if rel.endswith("/") else rel)
                expected_wiki.add(prefix+key)
        actual_wiki={p.relative_to(root).as_posix() for p in (root/"wiki").rglob("*") if p.is_file()}
        if actual_wiki!=expected_wiki:
            errors.append("Wiki file allowlist mismatch: "+str(sorted(actual_wiki^expected_wiki)))

        official = "https://dentitrace.studios216.com"
        product_routes = {official + p for p in ("/", "/faq", "/pricing", "/terms", "/privacy", "/refund-policy")}
        copyright_text = "\u00a9 2025-2026 Studios 216. All rights reserved."
        for page in sorted((root / "wiki").rglob("*.html")):
            parsed = WikiLinks()
            parsed.feed(page.read_text(encoding="utf8"))
            if copyright_text not in "".join(parsed.footer_text):
                errors.append(f"Missing canonical Wiki footer: {page.relative_to(root)}")
            if any(h.startswith(("/dentitrace/", "https://studios216.com/dentitrace/")) for h in parsed.links):
                errors.append(f"Stale institutional product link in Wiki: {page.relative_to(root)}")
            if page.is_relative_to(root / "wiki/dentitrace") and set(parsed.footer_links) != product_routes:
                errors.append(f"Incorrect official product footer links: {page.relative_to(root)}")
            if page.is_relative_to(root/"wiki/wattswise"):
                info=PROJECTS["wattswise"];expected={info["product_url"]+suffix for _,suffix in info["footer"]}
                if set(parsed.footer_links)!=expected: errors.append(f"Incorrect WattsWise footer links: {page.relative_to(root)}")

    from agent_context import validate
    approved_markdown, agent_errors = validate(REPO_ROOT, root, include_wiki, projects=projects)
    errors.extend(agent_errors)
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root)
        if path.name in excluded_names:
            errors.append(f"excluded file leaked into public artifact: {rel}")
        if excluded_suffixes and path.name.endswith(excluded_suffixes) and rel.as_posix() not in approved_markdown:
            errors.append(f"excluded file type leaked into public artifact: {rel}")
        if path.is_symlink():
            errors.append(f"symlink must not be present in public artifact: {rel}")

    duplicate_source_patterns = (
        "content/articles/es/*.html",
        "content/articles/en/*.html",
        "editorial/**/*.html",
    )
    for pattern in duplicate_source_patterns:
        for path in root.glob(pattern):
            errors.append(
                f"{path.relative_to(root)} is an internal/generated duplicate and must not be public"
            )

if errors:
    print("Publication boundary validation failed:")
    for item in errors:
        print(f"  - {item}")
    sys.exit(1)

file_count = sum(1 for path in root.rglob("*") if path.is_file())
print(f"Publication boundary validation passed for {file_count} public files.")
