"""Optional, standard-library maintenance of already-static HTML pages."""
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PERSON = {
    "@type": "Person",
    "@id": "#luca-gatt",
    "name": "Luca Gatt",
    "jobTitle": "Software Developer",
    "description": "Software Developer at MITA in Malta and MSc Information Systems student at the University of Malta.",
    "worksFor": {"@type": "Organization", "name": "MITA (Malta Information Technology Agency)"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Malta"},
    "hasCredential": {
        "@type": "EducationalOccupationalCredential",
        "name": "Microsoft Certified: Azure Fundamentals",
        "credentialCategory": "Certification",
        "recognizedBy": {"@type": "Organization", "name": "Microsoft"},
    },
    "sameAs": [
        "https://www.linkedin.com/in/luca-gatt/",
        "https://github.com/LucaGatt22",
        "https://github.com/LucaGatt",
        "https://lucagatt.wordpress.com/",
    ],
}


def production_url(value):
    if value == "":
        return ""
    parsed = urlsplit(value)
    if (
        parsed.scheme != "https" or not parsed.hostname
        or parsed.username or parsed.password or parsed.query or parsed.fragment
        or any(c.isspace() for c in value) or "\\" in value
        or any(part in (".", "..") for part in parsed.path.split("/"))
        or "%" in parsed.path or "<" in value or ">" in value
    ):
        raise ValueError("production_url must be an HTTPS origin with an optional plain repository path, without credentials, query or fragment.")
    return value.rstrip("/") + "/"


def replace_block(source, name, replacement):
    pattern = rf"<!-- {name}:start -->.*?<!-- {name}:end -->"
    block = f"<!-- {name}:start -->\n{replacement}\n  <!-- {name}:end -->"
    if re.search(pattern, source, re.S):
        return re.sub(pattern, lambda _: block, source, flags=re.S)
    marker = f"<!-- {name} -->"
    if marker not in source:
        raise ValueError(f"Missing {name} marker.")
    return source.replace(marker, block)


def localise(markup, prefix, active):
    markup = re.sub(r'\saria-current="page"', "", markup)
    nav = re.search(r"<nav\b.*?</nav>", markup, re.S)
    def link(match):
        attribute, value = match.groups()
        if urlsplit(value).scheme or value.startswith(("#", "//")):
            return match.group(0)
        in_nav = nav is not None and nav.start() <= match.start() < nav.end()
        current = ' aria-current="page"' if in_nav and attribute == "href" and value == active else ""
        return f'{attribute}="{prefix}{value}"{current}'
    return re.sub(r'(href|src)="([^"]+)"', link, markup)


def breadcrumb_schema(source, page_url, base):
    nav = re.search(r'<nav class="breadcrumbs".*?</nav>', source, re.S)
    if not nav:
        return None
    items = []
    for number, item in enumerate(re.findall(r"<li>(.*?)</li>", nav.group(), re.S), 1):
        name = html.unescape(re.sub(r"<[^>]+>", "", item)).strip()
        link = re.search(r'href="([^"]+)"', item)
        entry = {"@type": "ListItem", "position": number, "name": name}
        if base:
            if link:
                # Breadcrumb paths are relative to their containing page.
                from urllib.parse import urljoin
                entry["item"] = urljoin(page_url, html.unescape(link.group(1)))
            else:
                entry["item"] = page_url
        items.append(entry)
    return {"@type": "BreadcrumbList", "itemListElement": items}


def render_page(source, relative, header, footer, base, image):
    source = re.sub(r'<main id="main"(?![^>]*\btabindex=)', '<main id="main" tabindex="-1"', source)
    depth = len(relative.parts) - 1
    prefix = "../" * depth
    name = relative.as_posix()
    active = name if depth == 0 else f"{relative.parts[0]}.html"
    if relative.parts[0] == "articles":
        active = "articles/index.html"
    title_match = re.search(r"<title>(.*?)</title>", source, re.S)
    description_match = re.search(r'<meta name="description" content="([^"]+)">', source)
    if not title_match or not description_match:
        raise ValueError(f"{name}: title or description is missing.")
    title = html.unescape(title_match.group(1))
    description = html.unescape(description_match.group(1))
    source = re.sub(r"\s*<!-- shared-head:start -->.*?<!-- shared-head:end -->\s*", "\n", source, flags=re.S)
    # Adopt the hand-authored homepage's original shared elements on first use.
    source = re.sub(r'\s*<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', "", source)
    source = re.sub(r'\s*<link rel="(?:icon|stylesheet|canonical)"[^>]*>', "", source)
    source = re.sub(r'\s*<script(?: src="[^"]+" defer| type="application/ld\+json")>.*?</script>', "", source, flags=re.S)
    source = re.sub(r'\s*<base href="[^"]+">', "", source)
    is_article = relative.parts[0] == "articles" and relative.name != "index.html"
    page_url = base + ("" if name == "index.html" else name) if base else ""
    person = dict(PERSON)
    if base:
        person["@id"] = base + "#luca-gatt"
        person["url"] = base
        person["image"] = base + "assets/images/luca-gatt-logo.png"
    schema = {
        "@context": "https://schema.org",
        "@type": "ProfilePage" if name in ("index.html", "about.html") else "WebPage",
        "name": title,
        "description": description,
        "inLanguage": "en-GB",
        "author": person,
    }
    if schema["@type"] == "ProfilePage":
        schema["mainEntity"] = person
    if page_url:
        schema["url"] = page_url
        schema["@id"] = page_url + "#webpage"
        schema["isPartOf"] = {"@id": base + "#website"}
    if is_article:
        published = re.search(r'<time datetime="([^"]+)">', source)
        original = re.search(r'<a class="button original-link" href="([^"]+)"', source)
        if not published or not original:
            raise ValueError(f"{name}: article date or original source missing.")
        schema.update({
            "@type": "Article",
            "headline": title.split(" | ")[0],
            "author": person,
            "datePublished": published.group(1),
            "isBasedOn": html.unescape(original.group(1)),
        })
        if page_url:
            schema["mainEntityOfPage"] = page_url
            schema["image"] = base + image
    breadcrumb = breadcrumb_schema(source, page_url, base)
    graph = [schema]
    if name == "index.html" and base:
        graph.append({
            "@type": "WebSite",
            "@id": base + "#website",
            "url": base,
            "name": "Luca Gatt",
            "inLanguage": "en-GB",
            "publisher": {"@id": person["@id"]},
        })
    if breadcrumb:
        graph.append(breadcrumb)
    structured = {"@context": "https://schema.org", "@graph": graph} if len(graph) > 1 else schema
    if len(graph) > 1:
        schema.pop("@context")
    esc = lambda value: html.escape(value, quote=True)
    head = [
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:type" content="{"article" if is_article else "website"}">',
        '<meta property="og:locale" content="en_GB">',
        '<meta property="og:site_name" content="Luca Gatt">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(description)}">',
        f'<link rel="icon" href="{prefix}assets/icons/favicon.png" type="image/png" sizes="64x64">',
        f'<link rel="stylesheet" href="{prefix}assets/css/style.css">',
        f'<link rel="stylesheet" href="{prefix}assets/css/print.css" media="print">',
        f'<script src="{prefix}assets/js/main.js" defer></script>',
    ]
    if is_article:
        head.append(f'<meta property="article:published_time" content="{published.group(1)}">')
    if base:
        if name != "404.html":
            head.append(f'<link rel="canonical" href="{esc(page_url)}">')
        head.extend([
            f'<meta property="og:url" content="{esc(page_url)}">',
            f'<meta property="og:image" content="{esc(base + image)}">',
            '<meta property="og:image:alt" content="Luca Gatt — Software Developer at MITA and MSc Information Systems student">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta name="twitter:image" content="{esc(base + image)}">',
            '<meta name="twitter:image:alt" content="Luca Gatt — Software Developer at MITA and MSc Information Systems student">',
        ])
        if name == "404.html":
            head.insert(0, f'<base href="{esc(base)}">')
    head.append('<meta name="author" content="Luca Gatt">')
    head.append('<script type="application/ld+json">' + json.dumps(structured, ensure_ascii=False).replace("<", "\\u003c") + "</script>")
    source = source.replace("</head>", "  <!-- shared-head:start -->\n  " + "\n  ".join(head) + "\n  <!-- shared-head:end -->\n</head>")
    source = replace_block(source, "shared-header", '<a class="skip-link" href="#main">Skip to content</a>\n  ' + localise(header, prefix, active))
    footer_active = name if name in ("privacy.html", "disclosures.html") else ""
    source = replace_block(source, "shared-footer", localise(footer, prefix, footer_active))
    return source


def main():
    config = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
    base = production_url(config["production_url"])
    image = config["social_image"]
    if not (ROOT / image).is_file() or Path(image).is_absolute() or ".." in Path(image).parts:
        raise ValueError("social_image must reference an existing local asset inside the website.")
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site-header">.*?</header>', home, re.S).group()
    footer = re.search(r'<footer class="site-footer">.*?</footer>', home, re.S).group()
    pages = sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("articles/*.html")) + sorted(ROOT.glob("projects/*.html")) + sorted(ROOT.glob("research/*.html"))
    rendered = []
    for path in pages:
        source = path.read_text(encoding="utf-8")
        if path.name == "index.html" and path.parent == ROOT and "<!-- shared-header:start -->" not in source:
            source = re.sub(r'\s*<a class="skip-link" href="#main">.*?</a>', "", source)
            source = source.replace(header, "<!-- shared-header -->").replace(footer, "<!-- shared-footer -->")
        rendered.append((path, render_page(source, path.relative_to(ROOT), header, footer, base, image)))
    for path, source in rendered:
        path.write_text(source, encoding="utf-8")
    ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    sitemap = ET.Element("{http://www.sitemaps.org/schemas/sitemap/0.9}urlset")
    if base:
        for path in pages:
            relative = path.relative_to(ROOT).as_posix()
            if relative == "404.html":
                continue
            url = ET.SubElement(sitemap, "url")
            ET.SubElement(url, "loc").text = base + ("" if relative == "index.html" else relative)
    ET.ElementTree(sitemap).write(ROOT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    robots = "User-agent: *\nAllow: /\n"
    if base:
        robots += f"\nSitemap: {base}sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")
    print(f"Synchronised {len(pages)} static pages.")
    print("Production URLs and sitemap configured." if base else "Production URL unconfirmed: canonicals omitted; sitemap intentionally has no URLs. Configure before publication.")


if __name__ == "__main__":
    main()
