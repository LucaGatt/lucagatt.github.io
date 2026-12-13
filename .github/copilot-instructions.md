# Luca Gatt professional website

## Purpose and architecture
- Maintain a credible, restrained portfolio connecting software engineering, information systems, research and business.
- All published pages are complete static HTML, usable through `file:` and directly deployable without a build.
- Use semantic HTML5, mobile-first CSS, Grid/Flexbox and minimal vanilla JavaScript. No frontend frameworks, Node runtime, databases, backend, tracking or remote fonts.
- Shared tokens and components live in `assets/css/style.css`; print rules in `assets/css/print.css`. Native `details` provides secondary navigation.
- `tools/sync_site.py` is optional standard-library author maintenance, not a deployment requirement. The homepage header/footer are authoritative; this tool synchronises them, relative paths, active navigation and metadata in the committed static pages.
- Domain configuration is `site.config.json`. Leave production URLs absent until the owner supplies a confirmed HTTPS domain. Synchronise static metadata, robots and sitemap after changes.

## Content and privacy
- Use British English. Never fabricate employment, qualifications, project results, clients, testimonials or opinions.
- Verify claims against `CONTENT_SOURCES.md`. Record missing or uncertain information in `CONTENT_TODO.md`.
- Keep 2024 CV employment context explicit; never reinterpret historical “current” as current today.
- Distinguish coursework, original research, ongoing study, forks and collaborative contributions.
- Summarise articles; preserve publication dates, original URLs and third-party attribution.
- Separate referrals from the professional portfolio. Label sponsored links, review terms and disclose possible benefits. Do not activate cryptocurrency/financial offers without owner and compliance review.
- Never copy raw exports, CVs containing private details, credentials or private messages into this repository.
- Import tools write private drafts outside the site and do not auto-publish. Do not add analytics or third-party embeds without explicit approval and privacy updates.

## Engineering and validation
- Keep all internal paths relative; deeper pages use `../`. A configured 404 base URL handles nested missing routes.
- All functionality must progressively enhance a complete no-JavaScript page.
- Preserve keyboard operation, visible focus, skip links, accessible names, contrast, reduced motion and responsive layouts.
- Avoid invented screenshots; label original decorative artwork appropriately.
- Keep changes surgical and update directly related documentation.
- Run `python tools\validate_site.py` and `python -m unittest discover -s tests`. Check mobile/desktop, light/dark, filters and no-JavaScript behaviour in a browser.
- Do not claim Lighthouse 95+ or full WCAG conformance without actual measurement/audit.
- Do not deploy, purchase services or alter external accounts without explicit approval.
