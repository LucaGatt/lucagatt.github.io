"""Import explicitly supplied exports to private review drafts, never to the site."""
import argparse
import csv
import json
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 20 * 1024 * 1024
FIELDS = {
    "positions": ["Company Name", "Title", "Description", "Location", "Started On", "Finished On"],
    "education": ["School Name", "Degree Name", "Start Date", "End Date", "Notes", "Activities"],
    "certifications": ["Name", "Url", "Authority", "Started On", "Finished On", "License Number"],
    "skills": ["Name"],
    "posts": ["Date", "ShareLink", "ShareCommentary", "SharedUrl", "MediaUrl"],
    "comments": ["Date", "Link", "Message"],
}
NAMESPACES = {"wp": "http://wordpress.org/export/1.2/", "content": "http://purl.org/rss/1.0/modules/content/", "dc": "http://purl.org/dc/elements/1.1/"}


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.excluded = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.excluded += 1
        if not self.excluded and tag in ("p", "br", "div", "li", "h1", "h2", "h3"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.excluded:
            self.excluded -= 1

    def handle_data(self, data):
        if not self.excluded:
            self.parts.append(data)


def plain_text(markup):
    parser = PlainText()
    parser.feed(markup)
    return "".join(parser.parts).strip()


def check_size(path):
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("Export exceeds the 20 MiB safety limit. Supply a smaller explicit export.")


def wordpress_records(path):
    check_size(path)
    raw = path.read_bytes()
    if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise ValueError("XML document type and entity declarations are not accepted.")
    root = ET.fromstring(raw)
    records = []
    for item in root.findall("./channel/item"):
        status = item.findtext("wp:status", namespaces=NAMESPACES)
        kind = item.findtext("wp:post_type", namespaces=NAMESPACES)
        password = item.findtext("wp:post_password", default="", namespaces=NAMESPACES)
        if status != "publish" or password or kind not in ("post", "page"):
            continue
        records.append({
            "title": item.findtext("title", default=""),
            "source_url": item.findtext("link", default=""),
            "original_publication_date": item.findtext("wp:post_date", default="", namespaces=NAMESPACES),
            "original_publication_date_gmt": item.findtext("wp:post_date_gmt", default="", namespaces=NAMESPACES),
            "author": item.findtext("dc:creator", default="", namespaces=NAMESPACES),
            "type": kind,
            "categories": [category.text or "" for category in item.findall("category")],
            "text_for_review": plain_text(item.findtext("content:encoded", default="", namespaces=NAMESPACES)),
            "review_required": "Check public visibility, ownership, links, dates, factual claims and third-party attribution before publication.",
        })
    return records


def linkedin_records(path, kind):
    check_size(path)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not set(reader.fieldnames).intersection(FIELDS[kind]):
            raise ValueError(f"Unrecognised {kind} CSV headers. Expected recognised fields from: {', '.join(FIELDS[kind])}")
        records = []
        for row in reader:
            record = {key: row[key] for key in FIELDS[kind] if key in row and row[key]}
            if record:
                record["review_required"] = "Verify current accuracy and public visibility. Posts/comments may not be public. Do not auto-publish."
                records.append(record)
        return records


def write_draft(records, output, source_type):
    output = output.resolve()
    if output == ROOT or ROOT in output.parents:
        raise ValueError("Draft output must be outside the website directory to prevent accidental publication.")
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError("Draft already exists. Choose a new output path; existing drafts are never overwritten.")
    output.write_text(json.dumps({"source_type": source_type, "publication_status": "private review draft", "records": records}, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_type", choices=["wordpress", "linkedin"])
    parser.add_argument("input", type=Path)
    parser.add_argument("--kind", choices=list(FIELDS))
    parser.add_argument("--output", type=Path, required=True, help="New JSON draft file OUTSIDE the website directory.")
    args = parser.parse_args()
    if args.source_type == "linkedin" and not args.kind:
        parser.error("LinkedIn imports require --kind; supply one explicitly chosen CSV, never an entire account archive.")
    records = wordpress_records(args.input) if args.source_type == "wordpress" else linkedin_records(args.input, args.kind)
    write_draft(records, args.output, args.source_type)
    print(f"Created private review draft with {len(records)} records. No website content was published or changed.")


if __name__ == "__main__":
    main()
