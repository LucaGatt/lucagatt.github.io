import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from import_content import linkedin_records, wordpress_records, write_draft
from sync_site import ROOT, production_url, render_page
from validate_site import validate


class MaintenanceTests(unittest.TestCase):
    def test_domain_accepts_subpath_and_rejects_unsafe_values(self):
        self.assertEqual(production_url("https://portfolio.example/work"), "https://portfolio.example/work/")
        self.assertEqual(production_url(""), "")
        for value in ("http://example.com", "https://user:secret@example.com", "https://example.com/?query=1", "https://example.com/#fragment", "https://example.com/../private", "https://example.com/%2e%2e", "https://example.com\\path"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                production_url(value)

    def test_subpath_metadata_and_relative_navigation_are_idempotent(self):
        source = (ROOT / "articles/java-vscode-maven.html").read_text(encoding="utf-8")
        header = '<header class="site-header"><nav><a href="articles/index.html">Articles</a></nav></header>'
        footer = '<footer class="site-footer"><a href="contact.html">Contact</a></footer>'
        args = (Path("articles/java-vscode-maven.html"), header, footer, "https://portfolio.example/work/", "assets/images/social-card.png")
        output = render_page(source, *args)
        self.assertIn('href="../articles/index.html" aria-current="page"', output)
        self.assertIn('href="../contact.html"', output)
        self.assertIn('href="https://portfolio.example/work/articles/java-vscode-maven.html"', output)
        self.assertIn('"datePublished": "2024-12-05"', output)
        self.assertEqual(output, render_page(output, *args))

    def test_configured_404_uses_site_base_for_nested_missing_routes(self):
        source = (ROOT / "404.html").read_text(encoding="utf-8")
        output = render_page(source, Path("404.html"), '<header class="site-header"></header>', '<footer class="site-footer"></footer>', "https://portfolio.example/work/", "assets/images/social-card.png")
        self.assertIn('<base href="https://portfolio.example/work/">', output)
        self.assertNotIn('rel="canonical"', output)

    def test_wordpress_import_excludes_private_drafts_and_attachments(self):
        xml = '''<rss xmlns:wp="http://wordpress.org/export/1.2/" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>
          <item><title>Public</title><link>https://example.com/post</link><wp:status>publish</wp:status><wp:post_type>post</wp:post_type><wp:post_date>2024-01-01 10:00:00</wp:post_date><content:encoded><![CDATA[<p>Original text</p><script>not copied</script>]]></content:encoded></item>
          <item><title>Private</title><wp:status>private</wp:status><wp:post_type>post</wp:post_type></item>
          <item><title>Draft</title><wp:status>draft</wp:status><wp:post_type>post</wp:post_type></item>
          <item><title>Protected</title><wp:status>publish</wp:status><wp:post_type>post</wp:post_type><wp:post_password>not-public</wp:post_password></item>
          <item><title>Attachment</title><wp:status>publish</wp:status><wp:post_type>attachment</wp:post_type></item>
        </channel></rss>'''
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "export.xml"
            path.write_text(xml, encoding="utf-8")
            records = wordpress_records(path)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["text_for_review"], "Original text")
        self.assertEqual(records[0]["original_publication_date"], "2024-01-01 10:00:00")

    def test_xml_entities_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "export.xml"
            path.write_text('<!DOCTYPE rss [<!ENTITY private SYSTEM "file:///private">]><rss/>', encoding="utf-8")
            with self.assertRaises(ValueError):
                wordpress_records(path)

    def test_linkedin_import_discards_unrelated_private_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "Positions.csv"
            path.write_text("Company Name,Title,Email Address,Private Message\nExample,Developer,private@example.com,private text\n", encoding="utf-8")
            records = linkedin_records(path, "positions")
            draft = Path(directory) / "review.json"
            write_draft(records, draft, "linkedin")
            data = json.loads(draft.read_text(encoding="utf-8"))
            self.assertEqual(data["publication_status"], "private review draft")
            self.assertNotIn("Email Address", records[0])
            self.assertNotIn("Private Message", records[0])
            with self.assertRaises(FileExistsError):
                write_draft(records, draft, "linkedin")
        with self.assertRaises(ValueError):
            write_draft([], ROOT / "unsafe-draft.json", "linkedin")

    def test_unknown_linkedin_headers_fail_explicitly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "private.csv"
            path.write_text("Email Address,Message\nprivate@example.com,text\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                linkedin_records(path, "positions")

    def test_all_published_pages_and_links_are_valid(self):
        errors, pages, *_ = validate(ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(pages, 26)


if __name__ == "__main__":
    unittest.main()
