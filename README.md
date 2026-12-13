# Luca Gatt — professional website

A complete static professional portfolio connecting software development, information systems, research and business. **No runtime, package installation or build is required.** The site uses semantic HTML, CSS and a small progressive-enhancement JavaScript file.

## What is included

- 26 static HTML pages: homepage; about; career/education; ten project entries with five case studies; research overview and attributed artefact page; achievements; collaboration; resources; contact; privacy/disclosures; custom 404; seven article overviews and an article archive.
- Mobile-first Swiss editorial typography, navy/slate/teal bento grids, local system fonts, native secondary navigation, light/dark/system themes and print styles.
- Client-side project/article search and category filtering. All content and navigation work without JavaScript.
- Unique titles/descriptions, social metadata, Person/WebSite/ProfilePage/Article/BreadcrumbList structured data and canonical URLs at `https://lucagatt.github.io/`.
- Owner-supplied personal logo/favicon and a banner-based social preview, served locally; no remote fonts, trackers, embeds or fabricated screenshots.
- Public-source provenance, missing-content checklist and guarded review-only export imports.
- GitHub Pages compatibility and Cloudflare Pages security-header configuration.

## Structure

```text
index.html                  Homepage and authoritative shared header/footer
about.html                  Background and technical foundations
experience.html             Professional experience and University of Malta study
projects.html               Searchable project index
projects/                   Five documented case studies
research.html               Study, interests and publication context
research/                   Attributed research fork overview
achievements.html           Competitions, training and credentials
articles/                   Archive plus seven original-source overviews
services.html               Potential collaboration, not a consultancy claim
resources.html              Direct educational and cloud-storage links
contact.html                Public email, LinkedIn and GitHub links
privacy.html
disclosures.html
404.html
assets/css/                 Shared design tokens/components and print rules
assets/js/main.js           Theme and in-page filtering enhancements
assets/icons/               Personal-logo PNG favicon and legacy SVG
assets/images/              Personal logo, JPEG social preview and legacy artwork
site.config.json            Confirmed production URL and social image
tools/                      Optional standard-library maintenance/import/check tools
tests/                      Focused maintenance/privacy/path tests
.github/copilot-instructions.md
.github/TODO.md             Single owner-facing content checklist
.nojekyll
_headers                    Cloudflare static response headers
robots.txt
sitemap.xml
CONTENT_SOURCES.md
CHANGELOG.md
```

Folders for future images/documents need only be added when genuine assets exist. There are no empty visible components or fabricated records.

## Open locally on Windows

Open `index.html` in a modern browser, or use **Open in Default Browser** from VS Code if available. Relative paths support `file:` viewing, including nested case studies.

Optional HTTP preview with installed Python:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/`. Stop with Ctrl+C. Python is an optional author/testing aid, not a website dependency. Never place private exports or raw CVs inside this folder before starting a preview server.

## Production URL and metadata

The owner-supplied GitHub Pages address is configured in `site.config.json`:

```json
{
  "production_url": "https://lucagatt.github.io/",
  "social_image": "assets/images/social-card.jpg"
}
```

After metadata or shared navigation edits, the optional authoring command is:

```powershell
python tools\sync_site.py
```

Synchronisation writes complete static HTML, canonicals, absolute social URLs, structured-data IDs, the robots sitemap location and `sitemap.xml`. The non-indexable 404 page is excluded from the sitemap. No browser-side fetch or configuration dependency is introduced.

To migrate domains, change this one value, synchronise, commit and redeploy. Configure redirects at the old host separately. Preview deployments should not be indexed; apply provider-specific preview access/index controls without disabling the production site.

## Deploy to GitHub Pages

After factual review and domain configuration:

1. Create/use the intended GitHub repository. The initially empty workspace now has a local Git repository on `main`; no commit, remote repository or external account was created.
2. Commit the static files and push to your chosen branch. Verify no exports/private data are staged before committing, and configure the remote only when ready.
3. In **Settings → Pages**, select **Deploy from a branch**, choose the branch and **/(root)**.
4. Keep `.nojekyll` at the root. No Jekyll/build configuration is needed.
5. Use the actual Pages address in `site.config.json`, synchronise and commit if not already done.
6. Enable/enforce HTTPS when offered, then check live navigation, canonical/social URLs, 404 handling and sitemap.

Repository-subpath links use relative paths. A configured `<base>` in the 404 page routes links/assets back to the actual site root even from deeply nested missing URLs.

GitHub Pages does **not** apply `_headers`; it does not provide arbitrary custom response-header configuration. Do not claim these headers are active there. A separate approved proxy/CDN would be needed for additional header control.

## Alternative hosting: Cloudflare Pages

1. Push the reviewed site to GitHub.
2. In Cloudflare, create a **Pages** project connected to that repository.
3. Choose the production branch, framework preset **None**, leave the build command empty, and set the output directory to the repository root (`/` in the Pages dashboard).
4. Deploy the committed static files. There is no npm/Node/Python build step, Pages Function or database.
5. Confirm the assigned `pages.dev` or custom-domain address, configure `site.config.json` and commit the synchronised files.
6. Add a custom domain through the dashboard only when you choose to; verify DNS/HTTPS. Do not purchase services automatically.
7. Subsequent pushes to the configured branch redeploy automatically.

Cloudflare may redirect `.html` requests to clean equivalents; existing links still resolve. Check canonicals against the final host’s URL policy and use one consistent policy if later adding redirects.

`_headers` requests a restrictive CSP, no-referrer policy, nosniff, frame protection and disabled camera/microphone/location/payment capabilities. It permits only same-origin site assets and no script network connections. JSON-LD is inert structured data, not executable inline code. Header effectiveness and 404 status must be checked on the actual HTTPS deployment. Do not add HSTS preload or long-lived immutable caching without an explicit operational decision.

The current hosting target is GitHub Pages. Changing hosting providers requires owner approval and an updated privacy notice.

## Maintaining content

### Shared navigation, styling and SEO

Static HTML is authoritative; there are no runtime includes. Edit the homepage header/footer, then run the optional synchroniser to propagate relative links and current-page indicators. It preserves each page’s content/title/description and rebuilds marked shared blocks. The synchroniser is idempotent and needed only when making those authoring changes; deployment consumes the already-complete files.

Edit shared tokens/components in `assets/css/style.css`, and print behaviour in `assets/css/print.css`. JavaScript enhances existing pages; never hide primary content behind scripts.

### Add a project

1. Verify the facts, ownership, project status and source URL; update the source register.
2. Add a card to `projects.html` with the appropriate `data-category`. Add a real category option if necessary.
3. For a substantial project, copy a case-study HTML page, update title/description/body and breadcrumbs, and keep shared-block markers.
4. Use verified objectives, implementation and outcomes. If a personal retrospective or metric is unavailable, do not invent it.
5. Update featured homepage entries if appropriate and synchronise. The synchroniser finds new HTML pages in the existing page directories.

### Add an article

Use an existing article overview as the pattern. Keep the first `<time datetime>` as the original publication date, preserve original attribution, and keep an anchor with `class="button original-link"` pointing to the source. These supply Article structured data. Do not convert third-party reposts into Luca’s opinions.

For an entirely new original article, adapt the metadata tool deliberately so it uses its own publication source rather than incorrectly asserting an external original. Add the index card and category; verify dates and all links.

### Add employment or education

Edit `experience.html` with source-supported dates, organisation, exact qualification/title and concise responsibilities. Keep newest relevant records first. Reconfirm “current” records rather than copying historic wording. Do not expose confidential duties or private identifiers.

### Add a promotional offer

Keep it in `resources.html`. Include provider, description, realistic visitor benefit, source/link, terms, disclosure and last actual verification date. Mark referral/affiliate/sponsored links `rel="sponsored external noopener noreferrer"`. Provide a direct non-referral alternative where practical. Financial/crypto links require separate regulatory review before activation. No donation/payment link is activated until recipient details are confirmed.

## Safe export incorporation

Raw exports and generated review drafts must remain **outside this website directory and outside the repository**.

Examples using explicit local files:

```powershell
python tools\import_content.py wordpress "C:\Users\User\Documents\Exports\wordpress.xml" --output "C:\Users\User\Documents\PortfolioReview\wordpress-draft.json"
python tools\import_content.py linkedin "C:\Users\User\Documents\Exports\Positions.csv" --kind positions --output "C:\Users\User\Documents\PortfolioReview\positions-draft.json"
```

Supported LinkedIn kinds: `positions`, `education`, `certifications`, `skills`, `posts`, `comments`. Read `FIELDS` in the importer for recognised CSV headings; export formats vary. Unsupported headers fail explicitly instead of guessing. Supply only the selected CSV; the tool does not open a ZIP or read messages/connections.

WordPress WXR 1.2 import selects published posts/pages, ignores drafts/private statuses, password-protected posts and attachments, preserves author/dates/source URLs and produces text-only review content. XML DTD/entities are rejected and input size is capped at 20 MiB. Other access restrictions still require visibility review. No HTML/scripts are executed and no site page is automatically updated.

Imported data still needs human review for public visibility, ownership, private details, accuracy and third-party attribution. Output paths inside the website and overwriting existing drafts are rejected. Importing does not authorise publication.

## Optional validation when requested

Do not run tests, start servers, install dependencies, generate screenshots or perform additional validation unless requested. The existing offline checks are available when needed:

```powershell
python tools\validate_site.py
python -m unittest discover -s tests -v
```

Offline validation covers every local link/asset/fragment, unique titles/descriptions, HTML tag balance, landmarks, skip links, active navigation, labelled controls, external-link attributes, valid JSON-LD/SVG/XML, configured canonical/sitemap consistency and a 250 kB homepage-plus-shared-assets budget.

Browser checks should cover:
- 320/375/768/1280 px layouts; no horizontal overflow; text scaling.
- Light/dark/system themes and storage-denied/no-JavaScript behaviour.
- Project/article search, combined category/search, empty results and reset.
- Keyboard skip link, native Explore menu and Escape enhancement.
- Print layout; local files; HTTP root and subpath; configured 404 from nested missing routes.

These checks are not a full screen-reader audit or WCAG 2.2 AA certification. Lighthouse’s four 95+ targets are **goals, not achieved scores**. Live host security, SEO submission, external-link longevity and financial terms need post-configuration checks.

See `.github/TODO.md` for the single owner-facing checklist of missing professional details and optional content inputs. Source claims are documented in `CONTENT_SOURCES.md`. Neither document is linked from the public HTML.

The owner-supplied LinkedIn update of 13 December 2026 provides the current MITA role, earlier internship dates, 2025 degree completion, Azure Fundamentals certification, 2026 honours and project details. The final-year database research is summarised on `research.html`, and the project index also includes the Word2Vec movie-similarity work.

### Initial implementation results

- **8 focused standard-library tests passed**, including domain/subpath metadata, idempotent synchronisation, focusable landmarks, private-export exclusions, rejected XML entities and out-of-site draft storage.
- **26 pages and 849 local link/asset/fragment references passed** offline validation; unique metadata, balanced HTML, heading hierarchy, JSON-LD, SVG and sitemap configuration also passed.
- **104 normal viewport checks passed** across all pages at 320, 375, 768 and 1280 px. At 200% text size/375 px, closed/open menu checks exposed reflow issues which were fixed; all affected pages were rechecked.
- Project/article combined filtering, empty results and reset passed. With the only enhancement script blocked over HTTP, all eight projects/seven articles and native navigation remained usable.
- Light/dark/system theme changes worked with storage writes blocked, producing explicit warnings rather than failing. Keyboard skip navigation focuses the main landmark; native menu opening/Escape closing and print rules were checked.
- **958 rendered text samples** on five representative pages in light/dark mode met their calculated 4.5:1 or large-text 3:1 contrast threshold. This is a sample check, not a full accessibility audit.
- **All 26 pages were navigated under a real local `/portfolio/` HTTP prefix**, with CSS loaded. A loopback fixture applied the supplied CSP and reported no CSP errors; filtering also worked under that policy.
- The homepage plus all shared assets, including the social PNG, totals **under 50 kB uncompressed** against a 250 kB budget. This is an asset-size check, not a Lighthouse score.
- The temporary servers were stopped. No public deployment occurred. Lighthouse, live provider headers/404 status, screen-reader behaviour and external destination longevity remain unmeasured.
