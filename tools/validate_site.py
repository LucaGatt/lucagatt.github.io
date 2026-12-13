"""Offline checks for links, landmarks, metadata, structured data and asset budgets."""
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

from sync_site import ROOT, production_url

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.meta = {}
        self.counts = Counter()
        self.stack = []
        self.errors = []
        self.title = ""
        self.json_blocks = []
        self.current_json = None
        self.current_links = []
        self.controls = []
        self.labels = []
        self.canonical = []
        self.lang = ""
        self.heading_level = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.counts[tag] += 1
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            if level > self.heading_level + 1:
                self.errors.append(f"Skipped heading level before {tag}.")
            self.heading_level = level
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag == "main" and attrs.get("tabindex") != "-1":
            self.errors.append("Skip-link main landmark must be programmatically focusable.")
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "href" in attrs:
            self.links.append(attrs["href"])
        if "src" in attrs:
            self.links.append(attrs["src"])
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property") or "charset"
            if key in self.meta:
                self.errors.append(f"Duplicate metadata: {key}")
            self.meta[key] = attrs.get("content", attrs.get("charset", ""))
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        if attrs.get("aria-current") == "page":
            self.current_links.append(attrs.get("href"))
        if tag in ("input", "select"):
            self.controls.append(attrs.get("id", ""))
        if tag == "label":
            self.labels.append(attrs.get("for"))
        if tag == "img" and "alt" not in attrs:
            self.errors.append("Image without alternative text.")
        if tag == "a" and attrs.get("href", "").startswith("https://"):
            if not {"noopener", "noreferrer"}.issubset(attrs.get("rel", "").split()):
                self.errors.append(f"External link missing safety attributes: {attrs['href']}")
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.current_json = ""
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            self.errors.append(f"Unexpected void closing tag: {tag}")
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"Mismatched closing tag: {tag}")
        else:
            self.stack.pop()
        if tag == "script" and self.current_json is not None:
            self.json_blocks.append(json.loads(self.current_json))
            self.current_json = None

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "title":
            self.title += data
        if self.current_json is not None:
            self.current_json += data


def validate(root):
    paths = sorted(root.glob("*.html")) + sorted(root.glob("articles/*.html")) + sorted(root.glob("projects/*.html")) + sorted(root.glob("research/*.html"))
    config = json.loads((root / "site.config.json").read_text(encoding="utf-8"))
    base = production_url(config["production_url"])
    pages = {}
    errors = []
    for path in paths:
        source = path.read_text(encoding="utf-8")
        page = Page()
        page.feed(source)
        pages[path.resolve()] = page
        name = path.relative_to(root).as_posix()
        errors.extend(f"{name}: {error}" for error in page.errors)
        if page.stack:
            errors.append(f"{name}: unclosed HTML tags {page.stack}")
        if not source.lower().startswith("<!doctype html>") or page.lang != "en-GB":
            errors.append(f"{name}: missing HTML5 doctype or British English language.")
        for tag, expected in (("main", 1), ("h1", 1), ("header", 1), ("footer", 1), ("title", 1)):
            if page.counts[tag] != expected:
                errors.append(f"{name}: expected one {tag}.")
        for key in ("description", "viewport", "charset", "og:title", "og:description", "og:type", "og:locale", "twitter:card", "twitter:title", "twitter:description"):
            if not page.meta.get(key):
                errors.append(f"{name}: missing {key} metadata.")
        if len(page.ids) != len(set(page.ids)):
            errors.append(f"{name}: duplicate IDs.")
        if "main" not in page.ids or "#main" not in page.links:
            errors.append(f"{name}: missing skip-link target.")
        if name != "404.html" and len(page.current_links) != 1:
            errors.append(f"{name}: missing or duplicate active navigation.")
        if any(control not in page.labels for control in page.controls):
            errors.append(f"{name}: unlabelled form control.")
        if not page.json_blocks:
            errors.append(f"{name}: missing structured data.")
        if "<!-- shared-header -->" in source or "<!-- shared-footer -->" in source:
            errors.append(f"{name}: unsynchronised shared content.")
        expected = base + ("" if name == "index.html" else name)
        if name != "404.html" and page.canonical != ([expected] if base else []):
            errors.append(f"{name}: canonical does not match confirmed domain.")
    for attribute in ("title",):
        duplicates = [value for value, count in Counter(getattr(page, attribute) for page in pages.values()).items() if count > 1]
        if duplicates:
            errors.append(f"Duplicate {attribute}s: {duplicates}")
    descriptions = Counter(page.meta["description"] for page in pages.values())
    if any(count > 1 for count in descriptions.values()):
        errors.append("Duplicate page descriptions.")
    link_count = 0
    external = set()
    for path, page in pages.items():
        for link in page.links:
            parsed = urlsplit(link)
            if parsed.scheme:
                if parsed.scheme == "http":
                    errors.append(f"{path.name}: insecure HTTP link {link}")
                elif parsed.scheme == "https":
                    external.add(link)
                elif parsed.scheme != "mailto":
                    errors.append(f"{path.name}: unexpected link scheme {link}")
                continue
            if parsed.netloc or parsed.path.startswith("/"):
                errors.append(f"{path.name}: non-portable root-relative link {link}")
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            link_count += 1
            if not target.is_file():
                errors.append(f"{path.name}: missing local target {link}")
            elif parsed.fragment and target.suffix == ".html" and parsed.fragment not in pages[target].ids:
                errors.append(f"{path.name}: missing fragment {link}")
    for svg in root.glob("assets/**/*.svg"):
        ET.parse(svg)
    sitemap = ET.parse(root / "sitemap.xml")
    locations = [element.text for element in sitemap.iter() if element.tag.endswith("loc")]
    expected_locations = [base + ("" if path.relative_to(root).as_posix() == "index.html" else path.relative_to(root).as_posix()) for path in paths if path.name != "404.html"] if base else []
    if set(locations) != set(expected_locations) or len(locations) != len(expected_locations):
        errors.append("Sitemap URLs do not match configured public pages.")
    robots = (root / "robots.txt").read_text(encoding="utf-8")
    if base and f"Sitemap: {base}sitemap.xml" not in robots:
        errors.append("Missing configured sitemap in robots.txt.")
    assets = [root / "assets/css/style.css", root / "assets/css/print.css", root / "assets/js/main.js", root / config["social_image"]]
    total = sum(asset.stat().st_size for asset in assets) + (root / "index.html").stat().st_size
    if total > 250_000:
        errors.append(f"Homepage plus all shared assets exceeds 250 kB: {total} bytes.")
    return errors, len(paths), link_count, len(external), total, bool(base)


def main():
    errors, pages, links, external, size, configured = validate(ROOT)
    if errors:
        for error in errors:
            print("FAIL:", error)
        raise SystemExit(1)
    print(f"PASS: {pages} pages; {links} local links/assets/fragments; {external} distinct external destinations; unique metadata, structured data, labelled controls and landmarks.")
    print(f"Homepage plus all shared assets (including social PNG): {size:,} bytes, below 250,000-byte budget.")
    print("Production sitemap/canonicals checked." if configured else "NOTICE: confirmed production URL required before publication. No invented canonical URLs are emitted.")
    print("Offline checks do not certify WCAG conformance, external availability or Lighthouse scores.")


if __name__ == "__main__":
    main()
