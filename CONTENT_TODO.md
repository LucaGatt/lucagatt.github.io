# Content review and publication checklist

The website is complete as a static portfolio, but these factual and hosting decisions require Luca’s review. Do not fill gaps with invented content.

## Before public publication

- [ ] Confirm the production HTTPS URL in `site.config.json`; run the optional synchronisation tool. Canonicals, absolute social URLs and populated sitemap are deliberately absent until then.
- [ ] Review all visible biographical content, current software developer status and MSc Information Systems enrolment.
- [ ] Confirm current employer, exact title, public responsibilities and start/end dates. The public 2024 CV cannot establish today’s employment.
- [ ] Confirm whether the Government of Malta student role ended and when. Historical “current” is explicitly labelled.
- [ ] Confirm MSc institution, course title and enrolment/expected completion dates.
- [ ] Supply exact bachelor’s graduation date and qualification wording. Degree start year/institution are sourced; graduation status is public but date is not.
- [ ] Review public email address and desired contact channels.
- [ ] Review Koofr referral relationship and current terms. Either verify and retain the disclosed original link, or remove it and keep the direct provider link.
- [ ] Review final hosting privacy notice and operational security-header support.
- [ ] Run live HTTPS checks and Lighthouse after hosting is configured; no Lighthouse scores are claimed.

## LinkedIn: missing because HTTP 999 blocked retrieval

- Current/past employers, job titles, dates and responsibilities.
- Full education history, postgraduate details and qualifications.
- Certifications, issuing bodies, dates and verification URLs.
- Projects, dissertation/research information, awards and hackathons.
- Posts, reposts and meaningful original professional comments.
- Professional interests and followed organisations.
- Public professional links/contact information beyond the supplied profile.

Provide an explicitly selected LinkedIn export rather than an entire account archive. Do not include private messages, connections, private email lists or contact data. The import tool accepts selected `Positions.csv`, `Education.csv`, `Certifications.csv`, `Skills.csv`, `Shares.csv` or `Comments.csv` with supported headers. It discards unrelated columns and writes drafts outside the website.

Export availability does **not** establish public visibility. Verify each post/comment’s visibility and originality before incorporating it. Reposts should normally link to the original author rather than be rewritten as Luca’s opinions. Followed interests/organisations need an explicitly reviewed source; the importer does not infer them.

## Research

- Undergraduate dissertation title, abstract, dates, supervisor, institution-approved public materials and repository.
- MSc topic, research question, abstract, methodology and status.
- Confirm whether database performance is a specific research programme or only an interest.
- Clarify Luca’s modifications to `IPDPS26-DVBP-MSc-variant`, relationship to MSc work, original authors, paper citation/DOI and publication status. The site currently labels it as a fork, not Luca’s paper.
- Supply reviewed methodology, dataset licences, experiment settings, results and reproducibility resources before making quantitative claims.

## Projects

- PArL README contains inconsistent completion statements; verify code generation, array/function behaviour and tests before claiming completion.
- Blue Rewards authentication limitations: retain source caveats until resolved and verified.
- Supply verified screenshots/demos, ownership permissions and descriptive alt text. None have been invented.
- Select and contextualise XOR/customer churn graphs and result files; no accuracy or performance metrics currently published.
- Clarify individual contributions to group UI and restaurant projects where definitive documentation differs from README summaries.
- `https://github.com/SamuelSammut/GAPT` returned 404. Provide a public replacement or approved summary; never bypass private access.
- Space Invaders: provide a project-specific public repository and permitted screenshots.
- Older `LucaGatt/portfolio` ZIP contents were not inspected; review before using individual examples. Do not imply the Collatz-named file proves a conjecture.
- Public Google Drive CV returned an image viewer, not readable facts. A fresh **redacted** professional CV would be preferable to copying the older raw PDF.

## Achievements and certifications

- Confirm CodeSprintMT fourth-place result through organiser records/credential text. Current wording attributes placement to the CV.
- Verify SOC advanced course certificate wording, issuer(s), dates and public link.
- Verify ECDL issuer/date/credential link.
- Clarify personal Bandit completion level; the article’s 33-level wording is ambiguous.
- Supply verified hackathons, competitions, awards or organisations only if real.
- Supply Erasmus+ dates/programme/destination if professionally relevant.

## Articles and WordPress exports

- WordPress sitemap’s canonical homepage, three sections and seven articles were retrieved; no missing canonical HTML page was found in that inventory.
- Original article bodies remain on WordPress. This website publishes attributed overviews, not full reproductions.
- A WordPress WXR XML export can reveal additional public posts/pages absent from the current sitemap. Use the importer for review-only drafts; it excludes non-published statuses and attachments and strips script/style markup.
- The importer excludes password-protected posts as well as private/draft statuses. Check any additional access restrictions manually; an export is not proof of unrestricted public access.
- Review the number-riddle reasoning before creating a new standalone mathematical explanation.
- Review Word printing attribution and permission before reproducing third-party quoted material.
- Update older Java/Maven/Windows guidance against official current documentation if republishing full tutorials.
- Verify the linked water-jug solution PDF before incorporating its results.

## Promotions, payments and legal review

- Nexo historical link exists in the private editorial register, not in active public HTML. Verify current referral terms and territorial eligibility and obtain appropriate Maltese/EU financial-promotion/regulatory review before activation.
- No historical cryptocurrency yields, security guarantees, discounts or rewards are republished.
- Confirm the Revolut payment recipient, payment conditions and intended voluntary-support wording. Link withheld until confirmed.
- Disclose compensation next to every future affiliate/referral/sponsored entry; record provider, benefit to visitor, conditions and last actual verification date.
- Review tax/business obligations if income, paid services or digital products are introduced. No consultancy, charity or accreditation status is claimed.
- No analytics/cookies by default; privacy review is required before any future tracking or embed integration.

## Recommended additions after review

- Approved professional portrait and a redacted downloadable CV.
- Original research abstracts and properly cited reproducibility materials.
- Stronger case studies with verified results, screenshots and personal lessons learnt.
- Fresh original articles, rather than fabricated LinkedIn commentary.
- Custom domain, Search Console registration and measured accessibility/performance audit.
- Optional privacy-conscious analytics only with explicit approval and an updated notice.
