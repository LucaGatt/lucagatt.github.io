# Luca Gatt's professional portfolio

## Purpose and content
- This is Luca Gatt's personal professional, academic and technical portfolio, connecting software development, Information Systems, research and business.
- Use professional, natural British English and first-person language where appropriate.
- Never expose AI-generation commentary, internal instructions, source-access limitations, verification reminders or owner-facing notes in public content. Keep necessary owner reminders only in `.github/TODO.md`, separate from published pages.
- Never fabricate employment history, qualifications, awards, certifications, research findings, project metrics, professional experience, clients or testimonials.
- Use the latest available LinkedIn information, CV and owner-provided materials; do not rely exclusively on outdated documents. Maintain provenance in `CONTENT_SOURCES.md` without publishing source-review commentary.
- Distinguish completed, ongoing and planned activities, awards, participation, training and certifications. Never reinterpret historical "current" employment as current today.
- Preserve legitimate academic attribution, original article dates and URLs, collaborative contributions, fork attribution, legal disclosures and genuine technical limitations.
- Omit inactive or unconfirmed offers. Label referral, affiliate and sponsored links beside the link and use `rel="sponsored"`. Do not activate financial promotions or payment links without owner approval and appropriate review.
- Never copy private exports, unredacted CVs, credentials or private messages into the repository. Import tools produce review-only drafts outside the site and never auto-publish.

## Architecture, design and SEO
- Keep every public page complete static HTML, usable through `file:` and deployable without a build. Retain native HTML, CSS and minimal vanilla JavaScript unless explicitly instructed otherwise.
- No frameworks, frontend dependencies, backend, databases, remote fonts, analytics or third-party embeds without explicit approval and privacy updates.
- Prefer shared tokens and reusable components in `assets/css/style.css` over duplicated inline styling. Keep print rules in `assets/css/print.css`.
- Maintain consistent navigation, typography, colour schemes, keyboard access, visible focus, skip links, accessible names, contrast, reduced motion and responsive layouts.
- All functionality progressively enhances a complete no-JavaScript page. Preserve native `details` navigation and existing filtering/theme behaviour.
- Every new public page needs a unique descriptive title and meta description, an accurate canonical URL, appropriate Open Graph/Twitter metadata, semantic HTML, one descriptive H1 and relevant factual structured data.
- The production URL is `https://lucagatt.github.io/`, configured in `site.config.json`. Keep internal links relative, including `../` for deeper pages; preserve configured 404 base handling.
- Update `sitemap.xml` whenever public pages are added, removed or renamed, excluding non-indexable pages. Keep the sitemap location in `robots.txt` consistent.
- The homepage header/footer are authoritative. `tools/sync_site.py` is optional standard-library author maintenance for shared navigation and SEO, not a deployment requirement. Commit the complete synchronised static pages.
- Reflect actual GitHub Pages hosting in privacy information. Do not claim `_headers` is applied by GitHub Pages.

## Workflow
- Make minimal, targeted modifications and update directly related documentation; avoid unrelated refactoring.
- Do not run tests, start servers, install dependencies, execute showcased projects, generate screenshots or perform unnecessary validation unless explicitly requested.
- Minimise token consumption, repeated file reads, redundant tool calls and unnecessary agent iterations.
- Do not claim Lighthouse scores, full WCAG conformance or performance results without actual measurement.
- Do not deploy, purchase services or alter external accounts without explicit approval.
