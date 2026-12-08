"""Studios216 crawler and AI-use preferences (declarations, not enforcement)."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.robotparser import RobotFileParser
from urllib.parse import quote
import json
import re

META = '<meta name="Bingbot" content="ai-training:disallow">'
REQUIRED_ALLOW = {"googlebot", "googlebot-image", "googlebot-video", "googlebot-news", "bingbot", "oai-searchbot", "chatgpt-user", "claude-searchbot", "claude-user", "perplexitybot", "perplexity-user", "applebot", "amzn-searchbot", "amzn-user", "mistralai-index", "mistralai-user", "duckassistbot", "google-extended"}
REQUIRED_DENY = {"gptbot", "claudebot", "applebot-extended", "ccbot", "amazonbot", "mistralai-training", "meta-externalagent", "bytespider", "facebookbot", "__usage_ai-training"}

def load(source):
    policy = json.loads((source / "data/crawler-policy.json").read_text(encoding="utf-8"))
    actions = {}
    for group in policy["groups"]:
        if group["action"] not in {"Allow", "Disallow"} or not group["agents"] or not group["source"]:
            raise ValueError("Invalid crawler group")
        for agent in group["agents"]:
            key = agent.lower()
            if key in actions or not re.fullmatch(r"[\w*-]+", agent, re.ASCII):
                raise ValueError("Duplicate or invalid crawler token: " + agent)
            actions[key] = group["action"]
    if any(actions.get(a) != "Allow" for a in REQUIRED_ALLOW | {"*"}) or any(actions.get(a) != "Disallow" for a in REQUIRED_DENY):
        raise ValueError("Required discovery, training or wildcard contract violated")
    exceptions = [g for g in policy["groups"] if g["role"] == "google_training_exception"]
    if len(exceptions) != 1 or exceptions[0]["agents"] != ["Google-Extended"] or exceptions[0]["action"] != "Allow":
        raise ValueError("Google-Extended exception is required and exclusive")
    if policy["sitemap"] != "https://studios216.com/sitemap.xml" or policy["bing_training_meta"] != "ai-training:disallow":
        raise ValueError("Sitemap or Bing training contract violated")
    return policy

def render(policy):
    lines = ["# Studios216: public discovery and AI-use preferences.",
             "# Crawl access is not a license or authorization for model training.",
             "# Google-Extended is the sole explicit training exception.",
             "# Shared AI-training preference: emerging provider support in 2027.",
             "# Bing training preference takes effect on recrawl from 2027-02-01.",
             "# Unknown crawlers retain access for discovery; enforcement is separate.", ""]
    for group in policy["groups"]:
        lines.append("# " + group["role"])
        lines.extend("User-agent: " + a for a in group["agents"])
        lines.extend([group["action"] + ": /", ""])
    lines.append("Sitemap: " + policy["sitemap"])
    return "\n".join(lines) + "\n"

class BingMeta(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.values = []
        self.in_head = False
        self.outside = False
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        if tag == "head":
            self.in_head = True
        if tag == "meta":
            a = dict(attrs)
            if (a.get("name") or "").lower() == "bingbot":
                self.values.append(a.get("content") or "")
                if not self.in_head:
                    self.outside = True
    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False

def apply(source, dest):
    policy = load(source)
    expected = render(policy)
    if (source / "robots.txt").read_text(encoding="utf8") != expected or (dest / "robots.txt").read_text(encoding="utf8") != expected:
        raise ValueError("robots.txt must match data/crawler-policy.json")
    pages = sorted(dest.rglob("*.html"))
    for page in pages:
        text = page.read_text(encoding="utf8")
        meta = BingMeta(text)
        if meta.values:
            if meta.values != [policy["bing_training_meta"]] or meta.outside:
                raise ValueError("Conflicting Bing policy: " + str(page))
            continue
        if len(re.findall(r"</head\s*>", text, re.I)) != 1:
            raise ValueError("Expected one head: " + str(page))
        text = re.sub(r"</head\s*>", lambda m: "  " + META + "\n" + m[0], text, count=1, flags=re.I)
        page.write_text(text, encoding="utf8", newline="\n")
    return len(pages)

def validate(source, dest):
    try:
        policy = load(source)
        if (source / "robots.txt").read_text(encoding="utf8") != render(policy):
            return ["Source robots.txt differs from registered policy"]
        text = (dest / "robots.txt").read_text(encoding="utf8")
        if text != render(policy):
            return ["Artifact robots.txt differs from registered policy"]
        rp = RobotFileParser()
        rp.parse(text.splitlines())
        paths = {"/", "/robots.txt", "/sitemap.xml"}
        for file in dest.rglob("*"):
            if file.is_file():
                rel = file.relative_to(dest).as_posix()
                paths.add("/" + quote(rel, safe="/"))
                if rel.endswith("index.html"):
                    paths.add("/" + quote(rel[:-len("index.html")], safe="/"))
        errors = []
        for g in policy["groups"]:
            for agent in g["agents"]:
                token = "Unlisted-Discovery-Test" if agent == "*" else agent
                for path in sorted(paths):
                    if rp.can_fetch(token, "https://studios216.com" + path) != (g["action"] == "Allow"):
                        errors.append("Crawler policy mismatch: " + agent + " " + path)
        for file in dest.rglob("*.html"):
            meta = BingMeta(file.read_text(encoding="utf8"))
            if meta.values != [policy["bing_training_meta"]] or meta.outside:
                errors.append("Missing/conflicting Bing training preference: " + file.relative_to(dest).as_posix())
        return errors
    except (ValueError, OSError, KeyError, TypeError) as exc:
        return ["Crawler policy validation failed: " + str(exc)]
